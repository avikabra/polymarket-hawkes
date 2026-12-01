"""Extension 3: strike-ladder fit of the close-contract prices. One (mu, s) per event-day and end of window.

    uv run python scripts/analysis/18_ladder.py [--day midnight|close]
    uv run python scripts/analysis/18_ladder.py --synthetic [--reps 200]

Event = one company, one expiry; its close strikes K_1 < ... < K_n (kind == "close" rows of data/news/xi_contracts*.parquet
from 13_reaction.py; touch contracts are excluded, see paper/ladder.tex). The expiry is not stored in that file, so the
event key is (company_id, day, tau0): tau0 is a function of the expiry and t0 alone. With P_i the price of "S_T > K_i"
(1 - p for a "below" contract) the lognormal model says  Phi^-1(P_i) = (mu - ln K_i) / s  (mu = median log price at T,
s = sigma sqrt(tau)). At t0 and t1 separately we fit, with x_i = ln(K_i / S0):

  z_i = a + b x_i             WLS, s = -1/b, mu = ln S0 + a s       needs >= 2 strikes and b < 0
  z_i = a + b x_i + c x_i^2   needs >= 3 strikes; c_std = c s^2 = skew/6 (Gram-Charlier), s from the linear fit

Weights: w_i = phi(zhat_i)^2 / S_ETA^2, the inverse variance of z_i under i.i.d. quote noise of sd S_ETA (Cor. noise of
the paper: Var(z~) = S_ETA^2 / phi(z)^2). Two passes, first pass from the observed z. Q = sum w_i (z_i - zhat_i)^2 is
chi2(n - 2) under the lognormal model (Prop. overidentification). Strikes with p outside [PBAND, 1 - PBAND] are dropped
(clipped or in the tail where the delta method fails). Monotonicity: the raw ladder is tested (P_{i+1} > P_i is a
breach, significant when it exceeds 1.645 sqrt(2) S_ETA); the fitted line is monotone by construction (b < 0), and
a fit with b >= 0 is not used.

Window moves, with n = tau0 / dt, sigma = s / sqrt(tau):
  dmu_s   = (mu1 - mu0) / s0                      location move in units of the starting dispersion
  xi_mu   = dmu_s sqrt(n)                         the same in xi units (= xi_hat under constant sigma, Prop. decomposition)
  dln_s   = ln(s1 / s0), dln_sig = dln_s - ln(tau1/tau0)/2 = ln(sigma1 / sigma0)   dispersion move, raw and time-adjusted
  dc      = c_std1 - c_std0                       skew move (events with >= 3 strikes valid at both ends)
Tests on test days only (2026-08-28 to 2026-10-29): OLS with day-clustered SE and a day-block bootstrap (B draws of the
test days with replacement, seed SEED):
  xi_mu, dmu_s ~ s_hat   s_hat = out-of-sample ridge prediction of y_xi from u (ridge_check.parquet of 14_msrr.py)
  dln_sig, dln_s ~ ||u||  news size, standardized with the mean and sd over training days
  dc ~ s_hat (exploratory); xi_event ~ s_hat and xi_mu - xi_event ~ s_hat (does the ladder location add to the paper's xi)
Volatility premium: ln(sigma_imp0 / sigma_ewma), sigma_ewma as in 13_reaction.py (half-life 20 days, annualized).

Writes data/analysis/results/ladder_{events,coverage,shape,tests,volprem}.csv (results_close/ with --day close).
--synthetic simulates ladders with known mu, s shifts and quote noise through the same code and writes ladder_synthetic.csv.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2, norm, t as tdist

NEWS = Path("data/news")
A = Path("data/analysis")
TRAIN_END = pd.Timestamp("2026-08-27")
TEST_START = pd.Timestamp("2026-08-28")
TEST_END = pd.Timestamp("2026-10-29")
B = 10_000
SEED = 0
S_ETA = 0.005  # sd of the quote noise in price units (half a cent of bid-ask bounce, as in the paper)
PBAND = 0.02
BREACH_Z = norm.ppf(0.95)
HALF_LIFE = 20


# ---------------------------------------------------------------- one end of one ladder
def wls(x, z, deg):
    """WLS of z on 1, x, ..., x^deg with weights phi(zhat)^2 / S_ETA^2 (two passes). Returns theta, cov, Q."""
    X = np.vander(x, deg + 1, increasing=True)
    w = norm.pdf(z) ** 2 / S_ETA ** 2
    for k in (0, 1):
        cov = np.linalg.inv(X.T @ (w[:, None] * X))
        th = cov @ (X.T @ (w * z))
        zh = X @ th
        if k == 0:
            w = norm.pdf(zh) ** 2 / S_ETA ** 2
    return th, cov, float((w * (z - zh) ** 2).sum()), zh


def fit_end(x, P):
    """x = ln(K/S0) ascending, P = price of S_T > K at one end. Dict of fit results (nan when not identified)."""
    d = np.diff(P)
    o = dict(n_all=len(P), breach=int((d > 0).sum()), breach_sig=int((d > BREACH_Z * np.sqrt(2) * S_ETA).sum()),
             ok=False, n=0, mu=np.nan, s=np.nan, Q=np.nan, df=0, p_shape=np.nan, rmse=np.nan,
             c_std=np.nan, c_t=np.nan, Q2=np.nan, quad_mono=np.nan)
    keep = (P >= PBAND) & (P <= 1 - PBAND)
    o["n"] = int(keep.sum())
    if o["n"] < 2:
        return o
    xk, z = x[keep], norm.ppf(P[keep])
    th, cov, Q, zh = wls(xk, z, 1)
    o.update(Q=Q, df=o["n"] - 2, rmse=float(np.sqrt(np.mean((z - zh) ** 2))))
    if o["df"] > 0:
        o["p_shape"] = float(chi2.sf(Q, o["df"]))
    if th[1] >= 0:
        return o  # fitted line is not a decreasing probit: no valid (mu, s)
    s = -1 / th[1]
    o.update(ok=True, s=s, mu=th[0] * s)  # mu relative to ln S0, added back by the caller
    if o["n"] >= 3:
        th2, cov2, Q2, _ = wls(xk, z, 2)
        o.update(c_std=th2[2] * s ** 2, c_t=th2[2] / np.sqrt(cov2[2, 2]), Q2=Q2,
                 quad_mono=bool(((th2[1] + 2 * th2[2] * xk[[0, -1]]) <= 0).all()))
    return o


def fit_events(xc):
    """xc: contract rows (company_id, day, tau0, tau1, dt, strike, S0, p0, p1, below, weight, xi). One row per event-day."""
    xc = xc[xc["kind"] == "close"].copy()
    xc["k"] = np.round(xc["tau0"] * 252, 6)
    xc["P0"], xc["P1"] = (np.where(xc["below"], 1 - xc[c], xc[c]) for c in ("p0", "p1"))
    xc = xc.sort_values("weight", ascending=False).drop_duplicates(["company_id", "day", "k", "strike"]).sort_values("strike")
    rows = []
    for (co, day, k), g in xc.groupby(["company_id", "day", "k"], sort=False):
        S0 = g["S0"].iat[0]
        x = np.log(g["strike"].to_numpy(float) / S0)
        f0, f1 = fit_end(x, g["P0"].to_numpy()), fit_end(x, g["P1"].to_numpy())
        r = dict(company_id=co, day=day, sess0=k, tau0=g["tau0"].iat[0], tau1=g["tau1"].iat[0], dt=g["dt"].iat[0],
                 n_strikes=len(g), dollars=g["weight"].sum(), xi_event=np.average(g["xi"], weights=g["weight"]),
                 xi_hat_h20=g["xi_hat_h20"].iat[0])
        for j, f in enumerate((f0, f1)):
            r.update({f"{a}{j}": v for a, v in f.items()})
            r[f"mu{j}"] = f["mu"] + np.log(S0)
        rows.append(r)
    ev = pd.DataFrame(rows)
    ev["both"] = ev["ok0"] & ev["ok1"]
    n = ev["tau0"] / ev["dt"]
    ev["dmu_s"] = (ev["mu1"] - ev["mu0"]) / ev["s0"]
    ev["xi_mu"] = ev["dmu_s"] * np.sqrt(n)
    ev["dln_s"] = np.log(ev["s1"] / ev["s0"])
    ev["dln_sig"] = ev["dln_s"] - 0.5 * np.log(ev["tau1"] / ev["tau0"])
    ev["sigma0"] = ev["s0"] / np.sqrt(ev["tau0"])
    ev["dc"] = ev["c_std1"] - ev["c_std0"]
    return ev


# ---------------------------------------------------------------- inference
def ols(x, y, day):
    """y = a + c x, day-clustered SE for c (as ols in 15_score.py)."""
    xc = x - x.mean()
    c = (xc * y).sum() / (xc ** 2).sum()
    e = y - y.mean() - c * xc
    se = np.sqrt((pd.Series(xc * e).groupby(day).sum() ** 2).sum()) / (xc ** 2).sum()
    return c, se


def reg(x, y, day, name, xname, rng_seed=SEED):
    """OLS slope with clustered t and day-block bootstrap (B resamples of the days, multinomial counts)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    d, days = pd.factorize(day)
    D = len(days)
    S = np.zeros((D, 5))
    np.add.at(S, d, np.c_[np.ones(len(x)), x, y, x * y, x * x])
    c, se = ols(x, y, d)
    cnt = np.random.default_rng(rng_seed).multinomial(D, np.full(D, 1 / D), size=B)
    n_, sx, sy, sxy, sxx = (cnt @ S).T
    with np.errstate(all="ignore"):
        cb = (sxy - sx * sy / n_) / (sxx - sx ** 2 / n_)
    cb = cb[np.isfinite(cb)]
    return dict(test=name, x=xname, n_events=len(x), n_days=D, slope=c, se=se, t=c / se, p_t=2 * tdist.sf(abs(c / se), D - 1),
                boot_lo=np.percentile(cb, 2.5), boot_hi=np.percentile(cb, 97.5),
                boot_p=min(1.0, 2 * min((cb <= 0).mean(), (cb >= 0).mean())))


def run_tests(ev, rng_seed=SEED):
    """ev: event-days of the test period with s_hat and unorm columns."""
    ev = ev[ev["both"]]
    out = []
    specs = [("loc_xi_mu", "xi_mu", "s_hat", ev), ("loc_dmu_s", "dmu_s", "s_hat", ev), ("loc_xi_event", "xi_event", "s_hat", ev),
             ("loc_xi_mu_minus_xi_event", "xi_mu_m_xi", "s_hat", ev.assign(xi_mu_m_xi=ev["xi_mu"] - ev["xi_event"])),
             ("disp_dln_sig", "dln_sig", "unorm", ev), ("disp_dln_s", "dln_s", "unorm", ev),
             ("skew_dc_exploratory", "dc", "s_hat", ev)]
    for name, y, x, d in specs:
        d = d.dropna(subset=[y, x])
        if len(d) > 2 and d["day"].nunique() > 2:
            out.append(reg(d[x], d[y], d["day"].to_numpy(), name, x, rng_seed))
    return pd.DataFrame(out)


# ---------------------------------------------------------------- summaries
def coverage(xc, ev):
    rows = [("close contract rows", int((xc["kind"] == "close").sum())), ("event-days with a close strike", len(ev))]
    for m in (2, 3):
        rows += [(f"event-days with >= {m} strikes", int((ev["n_strikes"] >= m).sum())),
                 (f"event-days with >= {m} valid strikes at both ends", int(((ev["n0"] >= m) & (ev["n1"] >= m)).sum())),
                 (f"  and a valid fit at both ends", int((((ev["n0"] >= m) & (ev["n1"] >= m)) & ev["both"]).sum()))]
    rows += [("test-day event-days with a valid fit at both ends",
              int((ev["both"] & ev["day"].between(TEST_START, TEST_END)).sum()))]
    return pd.DataFrame(rows, columns=["stat", "value"])


def cluster_mean(y, day):
    y = np.asarray(y, float)
    e = y - y.mean()
    return y.mean(), np.sqrt((pd.Series(e).groupby(np.asarray(day)).sum() ** 2).sum()) / len(y)


def shape_table(ev):
    """Shape test and breaches by split and end: chi2 check of the lognormal fit, share of significant skew, no-arbitrage breaches."""
    rows = []
    for split, g in (("train", ev[ev["day"] <= TRAIN_END]), ("test", ev[ev["day"].between(TEST_START, TEST_END)])):
        for j in (0, 1):
            f = g[g[f"df{j}"] > 0]
            if len(f):
                rows += [(split, j, "n_shape_tests (n>=3 valid strikes)", len(f)),
                         (split, j, "pooled Q/df (1 = noise sd S_ETA)", f[f"Q{j}"].sum() / f[f"df{j}"].sum()),
                         (split, j, "share p_shape < 0.05 (0.05 under the model)", (f[f"p_shape{j}"] < 0.05).mean()),
                         (split, j, "median rmse of probit fit", f[f"rmse{j}"].median())]
            q = g[g[f"c_std{j}"].notna()]
            if len(q):
                rows += [(split, j, "n_quadratic_fits", len(q)), (split, j, "median skew gamma1 = 6 c_std", 6 * q[f"c_std{j}"].median()),
                         (split, j, "share |c t-stat| > 1.96", (q[f"c_t{j}"].abs() > 1.96).mean()),
                         (split, j, "share quadratic fit non-monotone", 1 - q[f"quad_mono{j}"].astype(float).mean())]
            rows += [(split, j, "n_ladders", len(g)), (split, j, "share with any monotonicity breach", (g[f"breach{j}"] > 0).mean()),
                     (split, j, "share with a significant breach", (g[f"breach_sig{j}"] > 0).mean()),
                     (split, j, "share with fitted b >= 0 (n>=2 valid)", ((g[f"n{j}"] >= 2) & ~g[f"ok{j}"]).sum() / max((g[f"n{j}"] >= 2).sum(), 1))]
    return pd.DataFrame(rows, columns=["split", "end", "stat", "value"])


def ewma_vol(px):
    """sigma_ewma on each (company, session): as 13_reaction.py, annualized."""
    px = px.dropna().drop_duplicates(["company_id", "date"]).sort_values(["company_id", "date"]).reset_index(drop=True)
    r = np.log(px["adj_close"]).groupby(px["company_id"]).diff()
    px["sig"] = (r ** 2).groupby(px["company_id"]).transform(lambda v: v.ewm(halflife=HALF_LIFE, min_periods=20).mean() ** 0.5) * np.sqrt(252)
    return px[["company_id", "date", "sig"]].dropna()


def vol_premium(ev, px):
    left = ev.assign(day=ev["day"].astype("datetime64[ns]")).sort_values("day")
    m = pd.merge_asof(left, ewma_vol(px).sort_values("date"), left_on="day", right_on="date", by="company_id")
    m = m[m["ok0"] & m["sig"].notna()].assign(prem=lambda d: np.log(d["sigma0"] / d["sig"]))
    m["split"] = np.where(m["day"] <= TRAIN_END, "train", "test")
    m["bucket"] = pd.cut(m["sess0"], [0, 5, 15, np.inf], labels=["<=5 sessions", "6-15 sessions", ">15 sessions"])
    rows = []
    for split, g in m.groupby("split"):
        for b, h in [("all", g)] + [(str(k), v) for k, v in g.groupby("bucket", observed=True)]:
            mean, se = cluster_mean(h["prem"], h["day"])
            rows.append(dict(split=split, bucket=b, n=len(h), mean_log_ratio=mean, se=se, median_sigma_imp=h["sigma0"].median(),
                             median_sigma_ewma=h["sig"].median()))
    return pd.DataFrame(rows)


def add_context(ev, close):
    sfx = "_close" if close else ""
    ck = pd.read_parquet(A / f"ridge_check{sfx}.parquet")
    sh = ck[(ck["predictor"] == "u") & (ck["target"] == "y_xi")][["company_id", "day", "yhat"]].rename(columns={"yhat": "s_hat"})
    sh["day"] = pd.to_datetime(sh["day"]).dt.normalize()
    s = pd.read_parquet(NEWS / "news_shocks.parquet", columns=["company_id", "day", "u"])
    s["unorm"] = np.linalg.norm(np.stack(s["u"].to_numpy()).astype(np.float64), axis=1)
    s["day"] = pd.to_datetime(s["day"]).dt.normalize()
    tr = s["unorm"][s["day"] <= TRAIN_END]  # standardize with training days only
    s["unorm"] = (s["unorm"] - tr.mean()) / tr.std()
    s["day"] += pd.Timedelta(days=int(close))  # close mode: the shock of D-1 meets the reaction of D (14_msrr.py)
    ev["day"] = pd.to_datetime(ev["day"]).dt.normalize()
    return ev.merge(sh, on=["company_id", "day"], how="left").merge(s[["company_id", "day", "unorm"]], on=["company_id", "day"], how="left")


# ---------------------------------------------------------------- synthetic ladders
def simulate(rng, n_days, n_events, beta=0.0, gamma_vol=0.0, skew=0.0, eta=S_ETA):
    """Contract rows like xi_contracts.parquet, plus truth. One-session windows, 5 to 13 strikes spaced over +-2.2 s0.
    Truth: xi_mu = beta s_hat + N(0,1); dln_sig = 0.03 (gamma_vol unorm + N(0,1)); probit z = -zeta + skew/6 (zeta^2 - 1)."""
    rows, truth = [], []
    for i in range(n_days):
        for e in range(n_events):
            n0 = rng.integers(2, 16)
            tau0, dt = n0 / 252, 1 / 252
            tau1, sig0, S0 = tau0 - dt, 0.4 * np.exp(0.3 * rng.standard_normal()), 100.0
            s_hat, un = rng.standard_normal(2)
            xi_mu = beta * s_hat + rng.standard_normal()
            sig1 = sig0 * np.exp(0.03 * (gamma_vol * un + rng.standard_normal()))
            s0, s1 = sig0 * np.sqrt(tau0), sig1 * np.sqrt(tau1)
            mu0 = np.log(S0) - sig0 ** 2 * tau0 / 2
            mu1 = mu0 + sig0 * np.sqrt(dt) * xi_mu
            m = rng.integers(5, 14)
            K = S0 * np.exp(mu0 - np.log(S0) + s0 * np.linspace(-2.2, 2.2, m))
            P = []
            for mu, s in ((mu0, s0), (mu1, s1)):
                zeta = (np.log(K) - mu) / s
                P.append(norm.cdf(-zeta + skew / 6 * (zeta ** 2 - 1)))
            Po = [np.clip(p + eta * rng.standard_normal(m), 0.001, 0.999) for p in P]
            co, day = f"c{e}", pd.Timestamp("2026-09-01") + pd.Timedelta(days=i)
            for j in range(m):
                rows.append(dict(company_id=co, day=day, kind="close", p0=Po[0][j], p1=Po[1][j], tau0=tau0, tau1=tau1, dt=dt,
                                 xi=(norm.ppf(Po[1][j]) * np.sqrt(tau1) - norm.ppf(Po[0][j]) * np.sqrt(tau0)) / np.sqrt(dt),
                                 xi_hat_h20=0.0, weight=1000.0 * (1 + j), strike=K[j], S0=S0, S1=S0, below=False))
            truth.append(dict(company_id=co, day=day, s_hat=s_hat, unorm=un, mu0_t=mu0, s0_t=s0, s1_t=s1, xi_mu_t=xi_mu,
                              dln_sig_t=np.log(sig1 / sig0), dmu_s_t=(mu1 - mu0) / s0, c_t=skew / 6))
    return pd.DataFrame(rows), pd.DataFrame(truth)


def synth_events(rng, **kw):
    xc, tr = simulate(rng, **kw)
    return fit_events(xc).merge(tr, on=["company_id", "day"]), xc


def synthetic(reps):
    rng = np.random.default_rng(SEED)
    out = []
    add = lambda s, v, **k: out.append(dict(scenario=s, stat=v[0], value=v[1], **k))
    # 1. identity of the decomposition, noise-free: xi_i = (xi_mu - sqrt(n) v z_i0) / (1 + v)
    xc, tr = simulate(rng, 20, 3, gamma_vol=1.0, eta=0.0)
    xc = xc.merge(tr[["company_id", "day", "xi_mu_t", "dln_sig_t", "s0_t", "s1_t"]], on=["company_id", "day"])
    xc = xc[xc[["p0", "p1"]].gt(0.001).all(axis=1) & xc[["p0", "p1"]].lt(0.999).all(axis=1)]  # clipped prices break the identity
    n, v = xc["tau0"] / xc["dt"], np.exp(xc["dln_sig_t"]) - 1
    rhs = (xc["xi_mu_t"] - np.sqrt(n) * v * norm.ppf(xc["p0"])) / (1 + v)
    add("noise_free", ("max |xi_i - (xi_mu - sqrt(n) v z0)/(1+v)|", float((xc["xi"] - rhs).abs().max())))
    dz = norm.ppf(xc["p1"]) - norm.ppf(xc["p0"])
    # (z1 - z0) = (dmu/s0 - z0 delta)/(1 + delta), exact
    dl = xc["s1_t"] / xc["s0_t"] - 1
    dmu_s = xc["xi_mu_t"] / np.sqrt(n)
    add("noise_free", ("max |dz - (dmu/s0 - z0 delta)/(1+delta)|", float((dz - (dmu_s - norm.ppf(xc["p0"]) * dl) / (1 + dl)).abs().max())))
    # 2. recovery with quote noise, lognormal truth
    ev, _ = synth_events(rng, n_days=200, n_events=3, beta=0.3, gamma_vol=0.5)
    e = ev[ev["both"]]
    for name, est, tru in [("ln(s0_hat/s0)", np.log(e["s0"] / e["s0_t"]), 0), ("(mu0_hat-mu0)/s0", (e["mu0"] - e["mu0_t"]) / e["s0_t"], 0),
                           ("xi_mu_hat - xi_mu", e["xi_mu"] - e["xi_mu_t"], 0), ("dmu_s_hat - dmu_s", e["dmu_s"] - e["dmu_s_t"], 0),
                           ("dln_sig_hat - dln_sig", e["dln_sig"] - e["dln_sig_t"], 0)]:
        d = est - tru
        add("recovery", (name + " bias", d.mean()), n=len(e)), add("recovery", (name + " rmse", np.sqrt((d ** 2).mean())), n=len(e))
        add("recovery", (name + " median abs", d.abs().median()), n=len(e))
    f = ev[ev["df0"] > 0]
    add("size_shape", ("share p_shape0 < 0.05", (f["p_shape0"] < 0.05).mean()), n=len(f))
    add("size_shape", ("pooled Q/df", f["Q0"].sum() / f["df0"].sum()), n=len(f))
    ev2, _ = synth_events(rng, n_days=200, n_events=3, skew=0.5)
    f, q = ev2[ev2["df0"] > 0], ev2[ev2["c_std0"].notna()]
    add("power_skew0.5", ("share p_shape0 < 0.05", (f["p_shape0"] < 0.05).mean()), n=len(f))
    add("power_skew0.5", ("share |c t| > 1.96", (q["c_t0"].abs() > 1.96).mean()), n=len(q))
    add("power_skew0.5", ("median 6 c_std (true 0.5)", 6 * q["c_std0"].median()), n=len(q))
    # 3. size and power of the two tests, day-clustered t and bootstrap, over reps datasets of 60 test days
    for scen, kw in [("null", dict(beta=0.0, gamma_vol=0.0)), ("alt_beta0.3_gamma1.0", dict(beta=0.3, gamma_vol=1.0))]:
        rej = {}
        for r in range(reps):
            ev, _ = synth_events(rng, n_days=60, n_events=3, **kw)
            t = run_tests(ev, rng_seed=r)
            for _, row in t[t["test"].isin(["loc_xi_mu", "disp_dln_sig"])].iterrows():
                for m, hit in (("t", abs(row["t"]) > tdist.ppf(0.975, row["n_days"] - 1)), ("boot", not (row["boot_lo"] <= 0 <= row["boot_hi"]))):
                    rej.setdefault((row["test"], m), []).append(hit)
        for (tn, m), h in rej.items():
            add(scen, (f"{tn} reject 5% ({m})", np.mean(h)), reps=reps)
    return pd.DataFrame(out)


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", choices=["midnight", "close"], default="midnight", help="step 78g day definition")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--reps", type=int, default=200)
    a = ap.parse_args()
    close = a.day == "close"
    sfx = "_close" if close else ""
    res = A / f"results{sfx}"
    res.mkdir(parents=True, exist_ok=True)
    if a.synthetic:
        s = synthetic(a.reps)
        s.to_csv(res / "ladder_synthetic.csv", index=False)
        print(s.to_string(index=False, float_format=lambda v: f"{v:.4g}"))
        return
    xc = pd.read_parquet(NEWS / f"xi_contracts{sfx}.parquet")
    xc["day"] = pd.to_datetime(xc["day"]).dt.normalize()
    ev = add_context(fit_events(xc), close)
    ev.to_csv(res / "ladder_events.csv", index=False)
    cov = coverage(xc, ev)
    cov.to_csv(res / "ladder_coverage.csv", index=False)
    shape = shape_table(ev)
    shape.to_csv(res / "ladder_shape.csv", index=False)
    px = pd.read_parquet("data/stocks/prices.parquet", columns=["company_id", "date", "adj_close"])
    px["date"] = pd.to_datetime(px["date"]).astype("datetime64[ns]")
    vp = vol_premium(ev, px)
    vp.to_csv(res / "ladder_volprem.csv", index=False)
    tests = run_tests(ev[ev["day"].between(TEST_START, TEST_END)])  # out of sample: test days only
    tests.to_csv(res / "ladder_tests.csv", index=False)
    for t in (cov, shape, vp, tests):
        print(t.to_string(index=False, float_format=lambda v: f"{v:.4g}"), "\n")


if __name__ == "__main__":
    main()
