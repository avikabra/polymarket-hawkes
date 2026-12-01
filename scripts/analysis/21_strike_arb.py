"""Trading test of the ladder: does the state-space model of 19_ladder_kalman.py create executable, profitable trades?

    .venv/bin/python scripts/analysis/21_strike_arb.py          (HPC project root; midnight windows)

Model (reused from 19_ladder_kalman.py: build_inputs, make_panel, fit_global, loglik). Parameters are fitted on TRAIN steps only (day < 2026-08-28).
Fair ladder of step (event, day t): h_i = Phi((m - ln K_i) / s), s = sigma sqrt(tau0) exp(v), with (mu, v) the filter's state after step t-1 (the
event's prior at its first step), mu moved toward the fair value x*_0 = ln S0 - sigma^2 tau0/2 (known at t0) by the one-window gain 1 - (1-kappa)^n, n = the
median train trade count per step. Nothing after t0 enters the ladder (no look-ahead). Rungs = "above" close-ladder contracts with a row that day (13_reaction.py).
Model trade: within the window [t0, t0 + 24h) the FIRST trade on a rung whose price p deviates from h_i by more than 2H (H = 0.0089 per leg, diag5 on HPC
trades, 2026-11-30): sell YES if p > h_i, buy YES if p < h_i, at p and the size of that trade. Executed at the trade itself, so its price is not stale.
Strike-order violation = the special case where adjacent rungs lo < hi are flagged on opposite sides (sell hi, buy lo) and p_hi > p_lo.
Model-free comparison: adjacent pair with p_hi > p_lo, sell hi / buy lo, credit c = p_hi - p_lo > 2H, using the latest trade of each rung, gap between the two
trades <= delta. Two selection rules: "first" (first moment in the window, causal) and "max" (largest credit that window, as in the first version of the test).
Simultaneity delta: main = median inter-trade time in the window of the less-active rung of the pair; sensitivity = quantiles of the pooled inter-trade gaps.
Holds: "next" = exit at the rung's price at the end of the next step window (needs a row there), "resolution" = payoff 1{YES}. Costs per $1 of payoff: model
trade net = gross - 2H (next, entry + exit) or gross - H (resolution); pair net = gross - 2H (resolution) or gross - 4H (next). Dollar P&L = net x size_usdc
(model: that trade; pair: min of the two). Train rows use in-sample parameters; test is the out-of-sample result.
Writes data/analysis/results/strike_arb_summary.csv.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import expit, ndtr

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("kal", ROOT / "scripts/analysis/19_ladder_kalman.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)
H = 0.0089
QS = [0.1, 0.25, 0.5, 0.75, 0.9]
OUT = Path("data/analysis/results")
DAY = 86400


def pair_moments(a: pd.DataFrame, b: pd.DataFrame, delta=None) -> pd.DataFrame:
    """a = trades of the lower strike, b = higher (cols ts, p, s); every trade moment with the latest trade of each. Rows with p_hi > p_lo."""
    t = pd.concat([a.assign(hi=False), b.assign(hi=True)]).sort_values("ts", kind="stable")
    last = {}
    for name, m in (("lo", ~t["hi"]), ("hi", t["hi"])):
        for c in ("ts", "p", "s"):
            last[f"{c}_{name}"] = t[c].where(m).ffill()
    d = pd.DataFrame(last).dropna()
    d["gap"], d["c"], d["size"] = (d["ts_hi"] - d["ts_lo"]).abs(), d["p_hi"] - d["p_lo"], np.minimum(d["s_lo"], d["s_hi"])
    d["ts"] = np.maximum(d["ts_lo"], d["ts_hi"])
    g = lambda x: np.diff(np.sort(x["ts"].to_numpy()))
    ga, gb = g(a), g(b)
    less = ga if len(a) < len(b) else gb  # fewer trades = less active
    d["delta"] = np.median(less) if len(less) else np.nan
    return d[d["c"] > 0], np.concatenate([ga, gb])


def main() -> None:
    I, cov, fl = K.build_inputs(False, False)
    P, st, xc = K.make_panel(I), fl["st"], fl["xc"]
    th = K.fit_global(P, False, K.FINE, P["wt"] * ~P["istest"])[0]["th"]  # train steps only
    print("train-fitted theta [logit_kappa, beta, log_omega, log_psi, log_q, log_P0v, log_P0mu] =", np.round(th, 4))
    tr = {}
    K.loglik(th, P, np.zeros_like(P["wt"]), tr)
    mu, v = (np.stack(tr[k], axis=1) for k in ("mu", "v"))
    E, T = P["E"], P["T"]
    fst = P["first"][:, None] == np.arange(T)[None, :]
    mp, vp = np.where(fst, P["xs0"], np.c_[np.zeros(E), mu[:, :-1]]), np.where(fst, P["v0"][:, None], np.c_[np.zeros(E), v[:, :-1]])
    nmed = float(np.median(P["n"][(P["wt"] > 0) & (P["k"] > 0) & ~P["istest"]]))
    gain = 1 - (1 - expit(th[0])) ** nmed
    mt, sc = mp + gain * (P["xs0"] - mp), P["s_start"] * np.exp(vp)

    mk = pd.read_parquet("data/polymarket/contracts/markets.parquet").drop_duplicates("condition_id").set_index("condition_id")
    xc = xc[(xc["kind"] == "close") & ~xc["below"] & xc["condition_id"].isin(mk.index[mk["outcome"].notna()])]
    files = sorted(Path("data/polymarket/trades/contract_type=close_ladder").glob("year=*/month=*/part-*.parquet"))
    tt = pd.concat([pd.read_parquet(f, columns=["market_id", "ts_s", "log_index", "price_raw", "size_usdc"]) for f in files])
    tt = tt[tt["market_id"].isin(xc["condition_id"].unique())].sort_values(["ts_s", "log_index"])
    by = {m: g.rename(columns={"ts_s": "ts", "price_raw": "p", "size_usdc": "s"})[["ts", "p", "s"]] for m, g in tt.groupby("market_id")}

    model, pairs, gaps = [], [], []
    R13 = K._load("scripts/ingest/13_reaction.py")
    for (e, t), g in xc.groupby(["ev", "t"]):
        day = st.at[(e, t), "day"]
        t0 = int(R13.et_ts(pd.DatetimeIndex([day + pd.Timedelta(days=1)]), 0)[0])
        g = g.sort_values("strike")
        win = {}
        for r, c, k in zip(g["r"], g["condition_id"], g["strike"]):
            x = by.get(c)
            x = x[(x["ts"] >= t0) & (x["ts"] < t0 + DAY)] if x is not None else None
            if x is not None and len(x):
                win[r] = (c, k, x.reset_index(drop=True))
        nxt = lambda r: P["p"][e, t + 1, r] if t + 1 < T and P["u"][e, t + 1, r] else np.nan
        fl_t = {}
        for r, (c, k, x) in win.items():  # model trades: first trade deviating by more than 2H
            h = ndtr((mt[e, t] - P["lnK"][e, t, r]) / sc[e, t])
            dev = x["p"].to_numpy() - h
            j = np.flatnonzero(np.abs(dev) > 2 * H)
            if len(j):
                j = j[0]
                side = -np.sign(dev[j])  # +1 buy YES
                p, o = x["p"].iat[j], float(mk.at[c, "outcome"])
                fl_t[r] = dict(ts=int(x["ts"].iat[j]), p=p, side=side)
                model.append(dict(day=day, ts=int(x["ts"].iat[j]), side=side, p=p, size=x["s"].iat[j], strike=k, ev=e, r=r, dev=dev[j], viol=False, gap=np.nan,
                                  pnl_res=side * (o - p) - H, pnl_next=side * (nxt(r) - p) - 2 * H))
        rs = list(win)
        for lo, hi in zip(rs[:-1], rs[1:]):  # adjacent rungs
            (cl, _, xl), (ch, _, xh) = win[lo], win[hi]
            d, gp = pair_moments(xl, xh)
            gaps.append(gp)
            ol, oh = float(mk.at[cl, "outcome"]), float(mk.at[ch, "outcome"])
            d = d.assign(day=day, pid=f"{e}-{t}-{lo}-{hi}", pnl_res=d["c"] - 2 * H + ol - oh, pnl_next=d["c"] - (nxt(hi) - nxt(lo)) - 4 * H)
            pairs.append(d)
            if lo in fl_t and hi in fl_t and fl_t[lo]["side"] > 0 > fl_t[hi]["side"] and fl_t[hi]["p"] > fl_t[lo]["p"]:  # opposite sides + strike-order violation
                for r in (lo, hi):
                    m = next(m for m in reversed(model) if m["r"] == r and m["ev"] == e and m["day"] == day)
                    m["viol"], m["gap"] = True, abs(fl_t[hi]["ts"] - fl_t[lo]["ts"])
    model, pairs, gaps = pd.DataFrame(model), pd.concat(pairs, ignore_index=True), np.concatenate(gaps)
    dq = {q: float(np.quantile(gaps, q)) for q in QS}
    print("pooled inter-trade gap quantiles (s):", {q: round(x, 1) for q, x in dq.items()})

    split = lambda d: {"train": d[d["day"] < K.TEST_START], "test": d[d["day"] >= K.TEST_START]}
    rows = []

    def add(method, delta, d, size_col="size"):
        for sp, x in split(d).items():
            for hold in ("next", "resolution"):
                pnl = x["pnl_next" if hold == "next" else "pnl_res"].dropna()
                s = x.loc[pnl.index, size_col]
                rows.append(dict(method=method, delta=delta, split=sp, hold=hold, n=len(pnl), months=x["day"].dt.to_period("M").nunique(),
                                 median_net=pnl.median(), total_net=pnl.sum(), mean_net=pnl.mean(), win_rate=(pnl > 0).mean(), median_size=s.median(),
                                 dollar_pnl=(pnl * s).sum()))
    add("model_all", "none", model)
    for lab, dl in [("median_less_active", None)] + [(f"q{int(q*100)}", x) for q, x in dq.items()]:
        vs = model[model["viol"] & ((model["gap"] <= dl) if dl is not None else True)]  # None: no gap limit
        add("model_violation_subset", "none" if dl is None else lab, vs)
        pe = pairs[(pairs["c"] > 2 * H) & (pairs["gap"] <= (pairs["delta"] if dl is None else dl))]
        add("model_free_first", lab, pe.sort_values("ts").groupby("pid").head(1))
        add("model_free_max", lab, pe.loc[pe.groupby("pid")["c"].idxmax()])
    res = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    res.to_csv(OUT / "strike_arb_summary.csv", index=False)
    with pd.option_context("display.width", 250, "display.max_columns", 30):
        print(res.to_string(index=False, float_format=lambda x: f"{x:.4g}"))


if __name__ == "__main__":
    main()
