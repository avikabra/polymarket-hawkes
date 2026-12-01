"""Sell the overpriced rungs, hold to resolution. Out-of-sample trading test of the ladder state-space model (19_ladder_kalman.py).

    .venv/bin/python scripts/analysis/20_longshot_trade.py     (HPC project root; writes data/analysis/results/longshot_trade.csv)

Why: Polymarket stock-ladder rungs price 1.26-1.49x the stock's own volatility at every horizon (sigma_PM / sigma_stock), and longshots under
10 cents lose about 19 cents per dollar on Polymarket (Cardozo & Rivero-Wildemauwe, arXiv 2609.12878), so rungs that need a big stock move
should be overpriced.
Universe: close-above and touch rungs of xi_contracts.parquet (13_reaction.py: p0 = last trade before t0, strike, tau0, S0, kind), through the
panels of 19_ladder_kalman.py (build_inputs, make_panel, fit_global, loglik; midnight windows; 19's build_inputs now also returns xc in its flags
dict, the only change to 19). Outcome: markets.parquet column `outcome` (Int8, 1 = YES paid, NA = unresolved, dropped), joined on condition_id.
A "below" close rung is traded in the complement frame of 19 (P = 1 - p, outcome 1 - o): selling P mirrors buying the below contract with the same
P&L per dollar at risk, so "sell" always means "sell the frame's YES" and p0 is the frame's price.
Signals (information up to t0 only), mispricing m, both from 19's h(.):
  model : theta fitted on the TRAIN window only (days < TEST_START), filter run forward; mu, v = the filtered state after the event's previous
          step (the event's prior x*_0, v0 at its first step). m = Polymarket model price h(mu, exp(v) sigma sqrt(tau0)) minus the stock-fair price
          h(x*_0, sigma sqrt(tau0)), x*_0 = ln S0 - sigma^2 tau0 / 2. close: Phi((mu - ln K)/s); touch: 2 Phi(-|ln K - mu|/s) (reflection).
  stock : comparison row, no state space: m = observed p0 minus the stock-fair price q = h(x*_0, sigma sqrt(tau0)).
  Sell YES when m > H, buy YES when m < -H (H is the cost actually paid: entry only, held to resolution, no exit trade).
P&L per $1 at risk: sell YES at p0 (buy NO at 1 - p0): ((1 - outcome) - (1 - p0) - H) / (1 - p0); buy YES: (outcome - p0 - H) / p0. Gross = same trades, H = 0.
Entry: one per contract, on its first day in the window with a row, a p0 and positive weight. Windows: test (day >= TEST_START) and, descriptively,
train (theta is fitted there, so in-sample). Aggregation: equal weight per contract within its resolution date (end_ts_utc, Eastern date), daily
series by resolution date, Sharpe per day and x sqrt(252). Event level: contracts of one (company, expiry, kind) ladder share a driver, so P&L is
averaged within the event and the Sharpe is across events (mean / sd, per event). Splits: p0 quintiles (of the traded contracts, per window,
signal and cost) and kind (close vs touch); gross vs net of cost.

Constants (constant -> value -> source):
  TEST_START  2026-08-28  14_msrr.py:45 step 83, same split as 15_score.py, 18_ladder.py, 19_ladder_kalman.py
  H           0.0089      half-spread, bounce regression on HPC trades (diag5 on HPC trades, 2026-11-30); = HALF_SPREAD in 19_ladder_kalman.py
  252         sessions/yr 13_reaction.py (tau = sessions / 252); annualization of the daily Sharpe
  FINE grid, theta fit    19_ladder_kalman.py main(--trade): fit_global(P, False, FINE, train weights)
  clip (0.001, 0.999)     CLAUDE.md invariant; 13_reaction.py contract_rows
  5 buckets   quintiles   the split asked for; cut points are the data's
  EWMA vol (half-life 20) 18_ladder.py via build_inputs
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("kalman19", ROOT / "scripts/analysis/19_ladder_kalman.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)
H, TEST_START = K.HALF_SPREAD, K.TEST_START  # 0.0089, 2026-08-28


def candidates(touch: bool, mk: pd.DataFrame) -> pd.DataFrame:
    """One row per contract-day with a signal: both mispricings, p0, outcome in the frame of p0, kind, event, day."""
    I, _, fl = K.build_inputs(False, touch)
    P, xc = K.make_panel(I), fl["xc"]
    kind = "touch" if touch else "close"
    th = K.fit_global(P, False, K.FINE, P["wt"] * ~P["istest"])[0]["th"]  # train window only
    print(kind, "train-fitted theta [logit_kappa, beta, log_omega, log_psi, log_q, log_P0v, log_P0mu] =", np.round(th, 4))
    tr = {}
    K.loglik(th, P, np.zeros_like(P["wt"]), tr)
    mu, v = (np.stack(tr[k], axis=1) for k in ("mu", "v"))
    E, T = P["E"], P["T"]
    fst = P["first"][:, None] == np.arange(T)[None, :]
    mp = np.where(fst, P["xs0"], np.c_[np.zeros(E), mu[:, :-1]])  # state known before this step: previous posterior, the prior at the first step
    vp = np.where(fst, P["v0"][:, None], np.c_[np.zeros(E), v[:, :-1]])
    h = lambda x, s: P["c"] * K.ndtr(P["os"] * (x[:, :, None] - P["lnK"]) / s[:, :, None])
    q_stock = h(P["xs0"], P["s_start"])
    q_pm = h(mp, P["s_start"] * np.exp(vp))
    p0 = np.clip(P["p0"], 0.001, 0.999)
    e, t, r = np.where(P["u"] & np.isfinite(P["p0"]) & (P["wt"] > 0)[:, :, None])
    d = pd.DataFrame(dict(ev=e, t=t, r=r, p0=p0[e, t, r], m_model=q_pm[e, t, r] - q_stock[e, t, r], m_stock=p0[e, t, r] - q_stock[e, t, r]))
    d = d.merge(xc[["ev", "t", "r", "condition_id", "company_id", "day", "below", "E"]], on=["ev", "t", "r"]).merge(mk, on="condition_id")
    d["y"] = np.where(d["below"] & (kind == "close"), 1 - d["outcome"], d["outcome"])
    d["kind"] = kind
    d["event"] = d["company_id"] + "|" + d["E"].astype(str) + "|" + kind
    return d.dropna(subset=["y"])


def pnl(d: pd.DataFrame, m: str, h: float) -> pd.DataFrame:
    d = d[(d[m] > H) | (d[m] < -H)].copy()
    d["pnl"] = np.where(d[m] > H, ((1 - d["y"]) - (1 - d["p0"]) - h) / (1 - d["p0"]), (d["y"] - d["p0"] - h) / d["p0"])
    return d


def stats(d: pd.DataFrame) -> dict:
    day, ev = d.groupby("res_day")["pnl"].mean(), d.groupby("event")["pnl"].mean()  # equal weight per contract within a resolution date
    sh = lambda x: x.mean() / x.std(ddof=1) if len(x) > 1 and x.std(ddof=1) > 0 else np.nan
    return dict(n=len(d), days=len(day), mean=day.mean(), sd=day.std(ddof=1), sharpe_day=sh(day), sharpe_ann=sh(day) * np.sqrt(252),
                hit=(d["pnl"] > 0).mean(), events=len(ev), event_mean=ev.mean(), event_sharpe=sh(ev))


def main():
    mk = pd.read_parquet("data/polymarket/contracts/markets.parquet", columns=["condition_id", "outcome", "end_ts_utc"]).drop_duplicates("condition_id")
    mk["outcome"] = mk["outcome"].astype(float)
    mk["res_day"] = mk["end_ts_utc"].dt.tz_convert("America/New_York").dt.tz_localize(None).dt.normalize()
    mk = mk.drop(columns="end_ts_utc")
    allc = pd.concat([candidates(False, mk), candidates(True, mk)], ignore_index=True)
    allc["window"] = np.where(allc["day"] >= TEST_START, "test", "train")
    allc = allc.sort_values("day").drop_duplicates(["condition_id", "window"])  # first day with a signal per contract and window
    rows = []
    for sig in ("m_model", "m_stock"):
        for win, w in allc.groupby("window"):
            for cost_name, c in (("gross", 0.0), ("net", H)):
                t = pnl(w, sig, c)
                if t.empty:
                    continue
                t["bucket"] = pd.qcut(t["p0"], 5, duplicates="drop").astype(str)
                groups = [("all", t)] + [(f"kind={k}", g) for k, g in t.groupby("kind")] + [(f"p0 {b}", g) for b, g in t.groupby("bucket")]
                rows += [dict(signal=sig, window=win, cost=cost_name, split=name, **stats(g)) for name, g in groups]
    out = pd.DataFrame(rows)
    Path("data/analysis/results").mkdir(parents=True, exist_ok=True)
    out.to_csv("data/analysis/results/longshot_trade.csv", index=False)
    print(out.to_string(index=False, float_format=lambda v: f"{v:.4g}"))


if __name__ == "__main__":
    main()
