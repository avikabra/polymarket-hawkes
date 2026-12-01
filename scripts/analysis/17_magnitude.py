"""Extension 2: does the size of a company's news predict the size of its Polymarket move? A test with no direction.

    uv run python scripts/analysis/17_magnitude.py [--day midnight|close] [--boot 10000] [--perms 1000]
    uv run python scripts/analysis/17_magnitude.py --synthetic [--reps 500]

Inputs: data/news/news_shocks.parquet (12_news_shock.py: company_id, day, u, E, Sbeta) and data/news/reactions.parquet
(13_reaction.py: company_id, day, y_xi, xi_hat_h20, m_xi_h20). Nothing is fitted, so there is no weight vector to keep
out of sample: u(k,D) uses a beta from earlier days and E uses a mean and sd from earlier days (12), and the test runs
on the test days (Aug 28 to Oct 29, 2026) and, as a sanity check, on the training days (before Aug 28).

For each news version v in {u, E, Sbeta} the size is the norm of the 2,560-vector, rank-transformed within each day over
all company-days with a shock to [-1,1] (the transform of 12_news_shock.py): g_v(k,D) = 2(r-1)/(n-1) - 1. Regressions
on company-days with day fixed effects a_D:

  xi2     xi^2 - 1   = a_D + gamma g_v + delta xi_hat^2 + e       (primary; xi = y_xi, xi_hat = xi_hat_h20)
  m2      m_xi^2     = a_D + gamma g_v + delta xi_hat^2 + e       (m_xi = xi - xi_hat, the move beyond the stock)
  xi2_nc  xi^2 - 1   = a_D + gamma g_v + e                        (no stock control; shows the bias, Prop. 3)

gamma > 0 says that bigger news goes with a larger squared move. Inference per (sample, spec, version): CR1 standard
error clustered by day; 10,000 resamples of whole days (seed 0) for a percentile interval and a two-sided p; Holm
across the three versions within (sample, spec). Placebo (specs with the stock control): g shuffled across companies
within each day, --perms times, giving a permutation p and the spread of gamma under no relation.

Writes data/analysis/results/magnitude_regressions.csv, magnitude_placebo.csv and magnitude_summary.md
(magnitude_*_close.* with --day close; the shock of D-1 meets the reaction of D, as in 14_msrr.py).

--synthetic needs no data: simulates xi = (1+kappa) xi_hat + zeta, zeta = N(0, omega^2) + compound Poisson jumps whose
rate rises with g, and reports size and power of the magnitude test next to the signed test and the noncentralities
of Prop. 2 (magnitude_synthetic.csv).
"""
from __future__ import annotations

import argparse
import sys
from math import erf, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
import pandas as pd

NEWS = Path("data/news")
RES = Path("data/analysis/results")
TRAIN_END = pd.Timestamp("2026-08-27")
TEST_START = pd.Timestamp("2026-08-28")
TEST_END = pd.Timestamp("2026-10-29")
VERSIONS = ["u", "E", "Sbeta"]
SPECS = {"xi2": ("t_xi2", True), "m2": ("t_m2", True), "xi2_nc": ("t_xi2", False)}  # target column, stock control?
SEED = 0


def Phi(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


def rank_g(x, day):
    """Rank to [-1,1] within each day (ties averaged; a day with one row gets 0), as in 12_news_shock.py."""
    r, n = x.groupby(day).rank(), x.groupby(day).transform("count")
    return (2 * (r - 1) / (n - 1).where(n > 1) - 1).fillna(0.0).where(x.notna())


def fe_fit(y, X, day):
    """OLS of y on X with day fixed effects. Returns beta, CR1 day-clustered se, and the demeaned (X, y)."""
    Z = np.c_[y, X]
    Z = Z - pd.DataFrame(Z).groupby(day).transform("mean").to_numpy()
    yd, Xd = Z[:, 0], Z[:, 1:]
    bread = np.linalg.inv(Xd.T @ Xd)
    beta = bread @ Xd.T @ yd
    sc = pd.DataFrame(Xd * (yd - Xd @ beta)[:, None]).groupby(day).sum().to_numpy()
    G, N, K = len(sc), len(y), Xd.shape[1]  # the day effects are nested in the clusters, so they add nothing to K
    se = np.sqrt(np.diag(bread @ (sc.T @ sc) @ bread * G / (G - 1) * (N - 1) / (N - K)))
    return beta, se, Xd, yd


def estimate(df, ver, spec):
    """Coefficients on [g_ver, xi_hat^2 (if controlled)] with day-clustered se."""
    col, ctrl = SPECS[spec]
    X = df[[f"g_{ver}"] + (["xh2"] if ctrl else [])].to_numpy()
    return fe_fit(df[col].to_numpy(), X, df["day"].to_numpy())


def boot_gamma(Xd, yd, day, B):
    """B resamples of whole days. Day effects are demeaned already, so only per-day cross-products are needed."""
    codes, k = pd.factorize(day)[0], Xd.shape[1]
    Sxx = pd.DataFrame((Xd[:, :, None] * Xd[:, None, :]).reshape(len(yd), -1)).groupby(codes).sum().to_numpy()
    Sxy = pd.DataFrame(Xd * yd[:, None]).groupby(codes).sum().to_numpy()
    D = len(Sxy)
    cnt = np.random.default_rng(SEED).multinomial(D, np.full(D, 1 / D), size=B)
    A, b = (cnt @ Sxx).reshape(B, k, k), cnt @ Sxy
    return np.linalg.solve(A, b[..., None])[:, 0, 0]


def two_sided_p(draws):
    return min(1.0, 2 * (min((draws <= 0).sum(), (draws >= 0).sum()) + 1) / (len(draws) + 1))


def holm(p):
    """Holm step-down adjusted p-values, in the order given."""
    p = np.asarray(p)
    o = np.argsort(p)
    adj = np.maximum.accumulate((len(p) - np.arange(len(p))) * p[o])
    out = np.empty(len(p))
    out[o] = np.minimum(adj, 1)
    return out


def placebo(Xd, yd, day, perms):
    """gamma with g shuffled across companies within each day. The day mean of g does not change, so the demeaned g is shuffled."""
    codes, k, N = pd.factorize(day)[0], Xd.shape[1], len(yd)
    rng = np.random.default_rng(SEED)
    g, x = Xd[:, 0], (Xd[:, 1] if k == 2 else None)
    out = []
    for _ in range(0, perms, 100):
        G = np.stack([g[np.lexsort((rng.random(N), codes))] for _ in range(min(100, perms - len(out)))])
        A, b = np.empty((len(G), k, k)), np.empty((len(G), k))
        A[:, 0, 0], b[:, 0] = (G ** 2).sum(1), G @ yd
        if k == 2:
            A[:, 0, 1] = A[:, 1, 0] = G @ x
            A[:, 1, 1], b[:, 1] = x @ x, x @ yd
        out.extend(np.linalg.solve(A, b[..., None])[:, 0, 0])
    return np.array(out)


def analyze(df, sample, B, perms):
    rows, plc = [], []
    for spec, (_, ctrl) in SPECS.items():
        part = []
        for ver in VERSIONS:
            beta, se, Xd, yd = estimate(df, ver, spec)
            day = df["day"].to_numpy()
            d = boot_gamma(Xd, yd, day, B)
            part.append({"sample": sample, "spec": spec, "version": ver, "n": len(df), "n_days": df["day"].nunique(),
                         "gamma": beta[0], "se_day": se[0], "t": beta[0] / se[0],
                         "p_t": 2 * (1 - Phi(abs(beta[0] / se[0]))), "ci_lo": np.quantile(d, 0.025), "ci_hi": np.quantile(d, 0.975),
                         "p_boot": two_sided_p(d), "delta": beta[1] if ctrl else np.nan})
            if ctrl:
                pg = placebo(Xd, yd, day, perms)
                plc.append({"sample": sample, "spec": spec, "version": ver, "gamma": beta[0], "placebo_mean": pg.mean(),
                            "placebo_sd": pg.std(ddof=1), "p_perm": (np.sum(np.abs(pg) >= abs(beta[0])) + 1) / (len(pg) + 1)})
        for r, h in zip(part, holm([r["p_boot"] for r in part])):
            rows.append({**r, "p_holm": h})
    return rows, plc


def load(close):
    sfx = "_close" if close else ""
    rx = pd.read_parquet(NEWS / f"reactions{sfx}.parquet", columns=["company_id", "day", "y_xi", "xi_hat_h20", "m_xi_h20"])
    rx["day"] = pd.to_datetime(rx["day"]).dt.normalize()
    df = rx.dropna()
    for ver in VERSIONS:
        sh = pd.read_parquet(NEWS / "news_shocks.parquet", columns=["company_id", "day", ver])
        sh["day"] = pd.to_datetime(sh["day"]).dt.normalize()
        sh[f"g_{ver}"] = rank_g(pd.Series(np.linalg.norm(np.stack(sh[ver].to_numpy()).astype(np.float32), axis=1), index=sh.index), sh["day"])
        sh["day"] += pd.Timedelta(days=int(close))  # close mode: shock of D-1 meets reaction of D
        df = df.merge(sh[["company_id", "day", f"g_{ver}"]], on=["company_id", "day"])
    df = df[df["day"] <= TEST_END].sort_values("day", kind="stable").reset_index(drop=True)
    df["t_xi2"], df["t_m2"], df["xh2"] = df["y_xi"] ** 2 - 1, df["m_xi_h20"] ** 2, df["xi_hat_h20"] ** 2
    return df, sfx


def summary(res, plc):
    f = lambda v: f"{v:.3g}"
    lines = ["# Magnitude test (17_magnitude.py)", "",
             "gamma = change in the squared standardized move per unit of g; the day's largest news against its smallest is 2 gamma.",
             "Holm across the three news versions; p_boot from 10,000 resamples of days.", ""]
    for samp in ["test", "train"]:
        lines += [f"## {samp} days", "", "| spec | version | n | gamma | se | 95% CI (boot) | p_boot | p_holm | delta |", "|---|---|---|---|---|---|---|---|---|"]
        for r in res[res["sample"] == samp].itertuples():
            lines.append(f"| {r.spec} | {r.version} | {r.n} | {f(r.gamma)} | {f(r.se_day)} | [{f(r.ci_lo)}, {f(r.ci_hi)}] | {f(r.p_boot)} | {f(r.p_holm)} | {f(r.delta)} |")
        lines.append("")
    lines += ["## Placebo (g shuffled within day)", "", "| sample | spec | version | gamma | placebo mean | placebo sd | p_perm |", "|---|---|---|---|---|---|---|"]
    lines += [f"| {r.sample} | {r.spec} | {r.version} | {f(r.gamma)} | {f(r.placebo_mean)} | {f(r.placebo_sd)} | {f(r.p_perm)} |" for r in plc.itertuples()]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- synthetic check

def simulate(rng, D, n, kappa=0.3, om2=0.3, mu0=0.2, mu1=0.0, j2=4.0, vt=0.0, stock_c=0.0):
    """xi = (1+kappa) xi_hat + zeta. zeta = N(0, om2) + sum of N ~ Poisson(mu0 + mu1 g) jumps of variance j2.
    xi_hat = sqrt(1 + stock_c (g+1)/2) (vt s + sqrt(1-vt^2) e): the stock moves more on big news when stock_c > 0, and
    the direction score s carries correlation vt with it. gamma = mu1 j2."""
    N, day = D * n, np.repeat(np.arange(D), n)
    g = rank_g(pd.Series(rng.lognormal(size=N)), day).to_numpy()
    s = rng.standard_normal(N)
    xh = np.sqrt(1 + stock_c * (g + 1) / 2) * (vt * s + np.sqrt(1 - vt ** 2) * rng.standard_normal(N))
    zeta = np.sqrt(om2) * rng.standard_normal(N) + np.sqrt(j2 * rng.poisson(mu0 + mu1 * g)) * rng.standard_normal(N)
    df = pd.DataFrame({"day": day, "g_u": g, "s": s, "y_xi": (1 + kappa) * xh + zeta, "xi_hat_h20": xh, "m_xi_h20": kappa * xh + zeta})
    df["t_xi2"], df["t_m2"], df["xh2"] = df["y_xi"] ** 2 - 1, df["m_xi_h20"] ** 2, df["xi_hat_h20"] ** 2
    return df


def predicted(D, n, kappa, om2, mu0, mu1, j2, vt, spec):
    """Noncentralities of Prop. 2 for stock_c = 0: lambda = sqrt(N) rho / sqrt(1 - rho^2), as sqrt(N) b / sd(resid)."""
    N, Vg = D * n, (n + 1) / (3 * (n - 1))
    mbar, Vmu = om2 + mu0 * j2, mu1 ** 2 * Vg
    load = kappa if spec == "m2" else 1 + kappa  # xi = (1+kappa) xi_hat + zeta, m_xi = kappa xi_hat + zeta
    vs2 = 4 * load ** 2 * mbar + 2 * mbar ** 2 + j2 ** 2 * (3 * mu0 + 2 * Vmu)  # residual variance of xi^2
    lam_m = sqrt(N) * mu1 * j2 * sqrt(Vg) / sqrt(vs2)
    lam_s = sqrt(N) * (1 + kappa) * vt / sqrt((1 + kappa) ** 2 * (1 - vt ** 2) + mbar)
    return lam_m, lam_s


SCENARIOS = {  # name: simulate kwargs, spec used for the magnitude test
    "null": ({}, "xi2"),
    "null, news moves the stock, control": ({"stock_c": 1.0}, "xi2"),
    "null, news moves the stock, no control": ({"stock_c": 1.0}, "xi2_nc"),
    "size only, gamma=0.4": ({"mu1": 0.1}, "xi2"),
    "size only, gamma=0.8": ({"mu1": 0.2}, "xi2"),
    "size only, gamma=0.8, target m2": ({"mu1": 0.2}, "m2"),
    "direction only, vt=0.1": ({"vt": 0.1}, "xi2"),
    "direction only, vt=0.2": ({"vt": 0.2}, "xi2"),
    "both, gamma=0.4 and vt=0.1": ({"mu1": 0.1, "vt": 0.1}, "xi2"),
}


def synthetic(reps, D=63, n=15):
    rng, rows = np.random.default_rng(SEED), []
    crit = 1.96
    for name, (kw, spec) in SCENARIOS.items():
        tm, ts = [], []
        for _ in range(reps):
            df = simulate(rng, D, n, **kw)
            b, se, _, _ = estimate(df, "u", spec)
            tm.append(b[0] / se[0])
            b, se, _, _ = fe_fit(df["y_xi"].to_numpy(), df[["s"]].to_numpy(), df["day"].to_numpy())
            ts.append(b[0] / se[0])
        tm, ts = np.array(tm), np.array(ts)
        lm, ls = predicted(D, n, kw.get("kappa", 0.3), 0.3, 0.2, kw.get("mu1", 0.0), 4.0, kw.get("vt", 0.0), spec)
        rows.append({"scenario": name, "spec": spec, "D": D, "n_per_day": n, "reps": reps,
                     "mag_mean_t": tm.mean(), "mag_reject": (np.abs(tm) > crit).mean(), "mag_pred_lambda": lm,
                     "mag_pred_power": Phi(lm - crit) + Phi(-lm - crit),
                     "sign_mean_t": ts.mean(), "sign_reject": (np.abs(ts) > crit).mean(), "sign_pred_lambda": ls,
                     "sign_pred_power": Phi(ls - crit) + Phi(-ls - crit)})
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", choices=["midnight", "close"], default="midnight")
    ap.add_argument("--boot", type=int, default=10_000)
    ap.add_argument("--perms", type=int, default=1000)
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--reps", type=int, default=500)
    a = ap.parse_args()
    RES.mkdir(parents=True, exist_ok=True)
    if a.synthetic:
        out = synthetic(a.reps)
        out.to_csv(RES / "magnitude_synthetic.csv", index=False)
        print(out.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
        return
    df, sfx = load(a.day == "close")
    rows, plc = [], []
    for sample, m in [("test", df["day"] >= TEST_START), ("train", df["day"] <= TRAIN_END)]:
        r, p = analyze(df[m].reset_index(drop=True), sample, a.boot, a.perms)
        rows += r
        plc += p
        print(sample, len(df[m]), "company-days", flush=True)
    res, plc = pd.DataFrame(rows), pd.DataFrame(plc)
    res.to_csv(RES / f"magnitude_regressions{sfx}.csv", index=False)
    plc.to_csv(RES / f"magnitude_placebo{sfx}.csv", index=False)
    (RES / f"magnitude_summary{sfx}.md").write_text(summary(res, plc))
    print(res.to_string(index=False, float_format=lambda v: f"{v:.4g}"))


if __name__ == "__main__":
    main()
