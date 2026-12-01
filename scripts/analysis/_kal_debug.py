"""Debug the 2-state ladder filter on real data (run on the HPC, send the output back).

    .venv/bin/python scripts/analysis/_kal_debug.py [--day midnight|close] [--touch]

Same build_inputs / make_panel / starts / fit_global / loglik as 19_ladder_kalman.py (lean "full" sample). Prints (1) input summaries, (2) the total
log-likelihood at the start values, at start with beta = 0, at the returned estimate and at the estimate with beta = 0, (3) the first (event, step)
where the likelihood term or the filter state is non-finite, at the start values and at the estimate, with that step's inputs, (4) the 5 most
negative likelihood terms at the start values with their inputs, (5) a beta section when news is nonzero: beta_hat, the log-likelihood at beta_hat and at
beta = 0 (other parameters held fixed, and re-optimized by three routes: local from the estimate, COARSE and FINE kappa grids), the beta profile grid and
where it hits the box, the 10 steps with the largest per-step likelihood change between beta_hat and 0, and exactly how news_t is built and enters.
"""
from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("lk", Path(__file__).resolve().parent / "19_ladder_kalman.py")
lk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lk)
np.set_printoptions(precision=5, suppress=False, linewidth=160)


def desc(name, x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    q = np.quantile(x, [0, .01, .05, .25, .5, .75, .95, .99, 1]) if len(x) else []
    print(f"{name:28s} n={len(x):6d} mean={x.mean() if len(x) else np.nan:.5g} sd={x.std() if len(x) else np.nan:.5g} quantiles(0,1,5,25,50,75,95,99,100%)={np.round(q, 5)}")


def show(label, P, st, tr, e, t):
    print(f"--- {label}: event {e} step {t}")
    row = st.loc[(e, t)] if (e, t) in st.index else None
    if row is not None:
        print(f"company={row['company_id']} day={row['day'].date()} n_t={row['n']} D_t={row['dsess']:.4f} tau0={row['tau0']:.6f} tau1={row['tau1']:.6f} "
              f"dt={row['dt']:.6f} sigma_stock={row['sig']:.4f} S0={row['S0']} S1={row['S1']}")
    print(f"s_stock sqrt(tau)={P['s'][e, t]:.6g} x*(centered)={P['xs'][e, t]:.6g} x*0={P['xs0'][e, t]:.6g} news={P['news'][e, t]:.6g} first_step={P['first'][e]}")
    u = P["u"][e, t]
    print("rungs: p =", P["p"][e, t][u], " lnK(centered) =", P["lnK"][e, t][u], " os =", P["os"][e, t][u], " c =", P["c"][e, t][u])
    for k in tr:
        print(f"  {k:8s} = {tr[k][e, t]!r}")
    print("  previous step state: " + ", ".join(f"{k}={tr[k][e, t - 1]!r}" for k in ("mu", "v", "V11", "V12", "V22")) if t > 0 else "  (first step)")


def run(label, th, P, news, st, wt):
    tr = {}
    total = lk.loglik(th, P, wt, tr)
    A = {k: np.stack(v, axis=1) for k, v in tr.items()}
    print(f"\n=== {label}: theta = {np.round(th, 5)}  [logit_kappa, beta, log_omega, log_psi, log_q, log_P0v, log_P0mu]   total loglik = {total}")
    fin = np.stack([np.isfinite(A[k]) for k in ("ll", "mu", "v", "V11", "V12", "V22")]).all(0)
    bad = np.argwhere(~fin)
    print(f"non-finite (event, step) cells: {len(bad)} of {fin.size}; events affected: {len(set(bad[:, 0]))}")
    if len(bad):
        e, t = bad[0]
        show(f"{label}: FIRST non-finite", P, st, A, e, t)
        if t > 0:
            print("  (the state is NaN here; the cause is at or before this step. Earliest non-finite ll for this event:)")
            ll_bad = np.where(~np.isfinite(A["ll"][e]))[0]
            print("  ll non-finite steps:", ll_bad)
    return A, total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", choices=["midnight", "close"], default="midnight")
    ap.add_argument("--touch", action="store_true")
    a = ap.parse_args()
    I, cov, flags = lk.build_inputs(a.day == "close", a.touch)
    st = flags["st"]
    news = bool(np.any(I["news"] != 0))
    P = lk.make_panel(I)
    wt = P["wt"]
    print("flags:", {k: v for k, v in flags.items() if k != "st"}, " news used:", news)
    print("\n(1) INPUT SUMMARIES (valid steps only)")
    v = wt > 0
    nz = P["news"][v]
    print(f"news_t: n_valid={v.sum()} n_nonzero={(nz != 0).sum()}")
    desc("news_t (nonzero)", nz[nz != 0])
    desc("news_t (all)", nz)
    desc("n_t", P["n"][v])
    desc("D_t (dsess)", P["dsess"][v])
    desc("s_stock = sigma sqrt(tau1)", P["s"][v])
    desc("tau1 (years)", st["tau1"])
    desc("tau0 (years)", st["tau0"])
    desc("sigma_stock", st["sig"])
    desc("x* centered", P["xs"][v])
    desc("rungs per step", P["k"][v])
    desc("prices p", P["p"][P["u"]])
    desc("v0 (event start log ratio)", P["v0"])
    print(f"psi0={P['psi0']} q0={P['q0']} pv0={P['pv0']} first-step range {P['first'].min()}..{P['first'].max()}")

    th0 = lk.starts(P, wt)
    f, grid, lls = lk.fit_global(P, news, lk.FINE, wt)
    th1 = f["th"]
    print("\n(2) TOTAL LOGLIK")
    for label, th in (("start", th0), ("start, beta=0", np.r_[th0[0], 0.0, th0[2:]]), ("returned estimate", th1), ("estimate, beta=0", np.r_[th1[0], 0.0, th1[2:]])):
        print(f"{label:22s} loglik = {lk.loglik(th, P, wt)}   theta = {np.round(th, 5)}")
    print(f"fit_global returned ll = {f['ll']}; profile lls over the kappa grid = {np.round(lls, 3)}")

    print("\n(3) FIRST NON-FINITE STEP")
    A0, _ = run("start values", th0, P, news, st, wt)
    A1, _ = run("returned estimate", th1, P, news, st, wt)

    print("\n(4) FIVE MOST NEGATIVE LIKELIHOOD TERMS AT THE START VALUES")
    ll = np.where(np.isfinite(A0["ll"]), A0["ll"], np.inf)
    for i in np.argsort(ll, axis=None)[:5]:
        e, t = np.unravel_index(i, ll.shape)
        print(f"ll = {A0['ll'][e, t]!r}")
        show("start values", P, st, A0, e, t)

    if news:
        beta_section(P, I, st, wt, th1, f)


def beta_section(P, I, st, wt, th1, f):
    print("\n(5) BETA SECTION")
    print("news_t enters the filter raw: muP = mu + kappa_t (x* - mu) + beta * news_t (19_ladder_kalman.py loglik); no division by s_t, no multiplication by n_t or D_t.")
    print("news_t is built in build_inputs as yhat * sigma_stock * sqrt(dt) (dt = window length in years, tau0 - tau1), yhat = ridge_check.parquet predictor u / target y_xi,")
    print("set to 0 for company-days without a yhat and for every day before TEST_START; so it is in log-price (mu) units per unit beta.")
    nzm = P["news"] != 0
    days = pd.to_datetime(st["day"]).to_numpy()
    ev, tt = st.index.get_level_values("ev").to_numpy(), st.index.get_level_values("t").to_numpy()
    nzd = pd.Series(days[nzm[ev, tt]])
    print(f"nonzero news steps: {nzm.sum()}, of which before TEST_START: {int((nzd < pd.Timestamp(lk.TEST_START)).sum())}, day range {nzd.min()} .. {nzd.max()}")
    desc("news_t nonzero", P["news"][nzm])
    b = th1[1]
    th_b0 = th1.copy()
    th_b0[1] = 0.0
    print(f"\nbeta_hat = {b!r}  (box {lk.BOX[1]})")
    print(f"loglik at estimate                          = {lk.loglik(th1, P, wt)!r}")
    print(f"loglik at beta=0, all other params fixed    = {lk.loglik(th_b0, P, wt)!r}   -> LR(fixed) = {2 * (lk.loglik(th1, P, wt) - lk.loglik(th_b0, P, wt))!r}")
    for label, fb in (("beta=0 re-optimized, local from estimate", lk.fit(P, False, x0=th_b0, wt=wt)), ("beta=0 re-optimized, COARSE kappa grid", lk.fit_global(P, False, lk.COARSE, wt)[0]),
                      ("beta=0 re-optimized, FINE kappa grid", lk.fit_global(P, False, lk.FINE, wt)[0])):
        print(f"loglik at {label:42s} = {fb['ll']!r}  LR = {2 * (f['ll'] - fb['ll'])!r}  theta = {np.round(fb['th'], 4)}")
    print(f"fit_global(FINE, news) ll = {f['ll']!r}, theta = {np.round(th1, 4)}")
    print("\nbeta profile (other params re-optimized from the estimate; dev = 2 (ll_hat - ll)):")
    grid = np.unique(np.r_[np.linspace(lk.BOX[1][0], lk.BOX[1][1], 11), b, b + np.array([-1, -.5, -.1, -.02, .02, .1, .5, 1])])
    grid = grid[(grid >= lk.BOX[1][0]) & (grid <= lk.BOX[1][1])]
    dev = []
    for g in grid:
        fg = lk.fit(P, True, fix_b=g, x0=th1, wt=wt)
        dev.append(2 * (f["ll"] - fg["ll"]))
        print(f"  beta={g:9.4f}  ll={fg['ll']:.4f}  dev={dev[-1]:.4f}  kappa={lk.expit(fg['th'][0]):.4f}")
    dev = np.array(dev)
    for side, idx in (("below", np.where(grid < b)[0][::-1]), ("above", np.where(grid > b)[0])):
        hit = [grid[j] for j in idx if dev[j] > 3.84]
        print(f"  first grid point {side} beta_hat with dev > 3.84: {hit[0] if hit else 'none (profile flat to the box edge)'}")
    tr1 = {}
    lk.loglik(th1, P, wt, tr1)
    A1 = {k: np.stack(v, axis=1) for k, v in tr1.items()}
    tr0 = {}
    lk.loglik(th_b0, P, wt, tr0)
    A0 = {k: np.stack(v, axis=1) for k, v in tr0.items()}
    diff = np.where(wt > 0, A1["ll"] - A0["ll"], 0.0)
    print(f"\nsum of per-step ll differences (beta_hat minus 0, others fixed) = {diff.sum()!r}; steps with a change > 1e-6: {(np.abs(diff) > 1e-6).sum()}")
    ar = np.argsort(-np.abs(diff), axis=None)[:10]
    for i in ar:
        e, t = np.unravel_index(i, diff.shape)
        row = st.loc[(e, t)]
        u = P["u"][e, t]
        print(f"event {e} step {t} {row['company_id']} {row['day'].date()}: dll={diff[e, t]:.4f} news_t={P['news'][e, t]:.6g} s_t={P['s'][e, t]:.5g} D_t={P['dsess'][e, t]:.3f} "
              f"n_t={P['n'][e, t]:.0f} prices={P['p'][e, t][u]} pred_mu(beta_hat)={A1['pred_mu'][e, t]:.5f} pred_mu(0)={A0['pred_mu'][e, t]:.5f}")


if __name__ == "__main__":
    main()
