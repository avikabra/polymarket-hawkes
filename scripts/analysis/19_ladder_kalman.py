"""Extension 4: state-space (extended Kalman) model of the strike ladder against the stock. Tests 1 and 2 of the upgrade report.

    .venv/bin/python scripts/analysis/19_ladder_kalman.py [--day midnight|close] [--touch] [--full-report]    (HPC; uv run python locally)
    .venv/bin/python scripts/analysis/19_ladder_kalman.py --touch --trade   (out-of-sample trading test, see trade_test)
    .venv/bin/python scripts/analysis/19_ladder_kalman.py --synthetic     (size / power / bias tables on panels shaped like the real one)

Default run (lean): the "full" sample only, maximum likelihood plus the profile interval for kappa. --full-report adds the train / test /
both_ends / no_violations samples, the day-cluster bootstrap and the parametric-bootstrap test of kappa = 1 (slow: hours).

Event e = (company, expiry); expiry key = tau0 * 252 + sessions elapsed at t0 = the expiry in session time (tau0 alone is not an event
id, see 18_ladder.py). One step per day on which the event has rows in data/news/xi_contracts*.parquet (13_reaction.py windows).
  State        mu_t = mu_{t-1} + k_t (x*_t - mu_{t-1}) + beta news_t + eta_t,   x*_t = ln S1 - sigma^2 tau1 / 2
               k_t = 1 - (1 - kappa)^{n_t},   Var eta_t = omega^2 n_t
               v_t = v_{t-1} + zeta_t,   zeta ~ N(0, q D_t)      v = log(sigma_Polymarket / sigma_stock), D_t = sessions since the last step
  Observation  p_it = h_i(mu_t, v_t) + e_it,  e ~ N(0, psi^2) in PRICE units (no |z| cutoff, no price band; only the pipeline's 0.001 / 0.999 clip)
               close-above (P = 1 - p for a "below" contract):  h = Phi((mu - ln K) / s)
               --touch (barrier rungs only: up above mu, down below mu):  h = 2 Phi(-|ln K - mu| / s)   (reflection principle, as 13_reaction.py)
               s_t = exp(v_t) sigma sqrt(tau1), sigma = the pipeline's EWMA stock vol (ewma_vol of 18_ladder.py)
The ladder scale is a second latent state (a global vol ratio does not fit: the log ratio varies mostly within events); q -> 0 nests a
per-event scale. The observation is nonlinear in (mu, v), so each step linearizes h at the predicted state (extended Kalman filter, Jacobian
in mu and v; Durbin & Koopman 2012 ch. 10) with a 2 x 2 update. Rungs are conditionally independent given the state, so a step is built from
sums over its rungs. A rung enters step t only if it has a row that day (13_reaction.py keeps a contract-day only when it traded in the
window), else it is missing and skipped. Prior at each event's first observed step: mu ~ N(x*_0, P0mu), the model's own fair value (a diffuse
start diverged when the first rungs sat at extreme prices: the Gauss-Newton fit left the data and the likelihood went flat), and
v ~ N(v0, P0v) with v0 the event's median per-step log ratio from the probit regression (the global median if the event has none). P0mu and P0v are
estimated by maximum likelihood. The posterior covariance is symmetrized; det(I + S M) >= 1 holds for PSD S and M and is imposed.
Start values come from the data: kappa from the naive slope c (1 - (1 - kappa)^{median n} = c); omega from the naive residual sd over
sqrt(median n); psi from the per-step weighted probit regression residuals (price units, steps with >= 3 rungs); q from the squared changes of
the per-step log ratio between consecutive fitted steps per session; P0v from the variance of that log ratio; P0mu from the mean square of (first-step GLS mu - x*_0).

Samples (full-report): "full", "train" / "test" (days before / from TEST_START: stability, and the touch-test window), "both_ends" (a rung needs a
row at t-1 too), "no_violations" (drops close event-days whose rung prices rise with the strike). kappa, omega, psi, q are market properties, so
"full" uses every day (no look-ahead). beta is identified only on test days: news_t = s_hat sigma sqrt(dt), s_hat = yhat of ridge_check.parquet
(14_msrr.py; predictor u, target y_xi; 0 for test company-days without one and 0 before the test); omitted when that file is missing.
Inference. 95% profile-likelihood interval for kappa (logit grid, chi2_1). Full report: day-cluster bootstrap (BOOT draws; multinomial day
counts multiply each day's one-step likelihood terms, the filter run on the intact series) and a parametric bootstrap for kappa = 1 (the
boundary makes the asymptotic LR unreliable at this noise): BOOT panels with the same design under the fitted kappa = 1 model, refit,
p = (1 + #{LR_b >= LR}) / (BOOT + 1). Also reported: kappa per trade, same-day closure 1 - (1 - kappa)^{median n}, half-life in trades.
n_t = trades on the event's rungs in (previous step end, this step end], from data/polymarket/trades (contract_type=*/year=*/month=*/part-*.parquet:
market_id, ts_s) mapped to events through data/polymarket/contracts/markets.parquet; if the trade files are missing, the smoke-test fallback
n_t = number of rungs with a row (a lower bound), flagged in the summary. Hand-rolled filter rather than statsmodels: one theta pooled over
~10^2 events and ~10^3 refits per validation run would be slow there.
Naive comparison (no filter, per-step probit GLS mu_hat at both ends as in 18_ladder.py, stale start prices included):
  dmu_hat = a + c (x*_t - mu_hat_{t-1})                       dmu_hat = a + b1 dx*_t + b2 (x*_{t-1} - mu_hat_{t-1})

Constants and where they come from (every number in this file):
  TEST_START 2026-08-28            14_msrr.py:45 (step 83), same split as 15_score.py and 18_ladder.py
  EWMA half-life 20, min 20 obs    18_ladder.py:56 and :216, 13_reaction.py:140 (HALF_LIVES, step 78a); the annualization sqrt(252) as there
  clip (0.001, 0.999)              CLAUDE.md invariant; applied in 13_reaction.py contract_rows (q0, q1)
  $1,000 filter, midnight windows  inherited through xi_contracts (13_reaction.py:49 FLOOR; windows step 74, 78g); not used here
  252 sessions per year            13_reaction.py tau = sessions / 252
  BOOT = 199                       p-value resolution 0.005; alpha (B + 1) is an integer for alpha = 0.05 (Davidson & MacKinnon 2000, Econometrica 68)
  SEED = 0                         the repo's seed (14_msrr.py rng, 18_ladder.py SEED)
  A_MAX = 27                       numerical: logit kappa = 27 is kappa = 1 - 2e-12, the kappa = 1 restriction
  BOX (A_MIN, log-omega, log-psi, log-q, log-P0v, log-P0mu)   numerical guards, not binding on real data (boundary hits are counted in the output)
  chi2_1 cutoff 3.84, 1.96         the 95% level
  objective sentinel 1e30         returned to the optimizer when the likelihood is not finite (numerical)
  HALF_SPREAD 0.0089               bounce regression on HPC trades (coordinator), used only by --trade
  profile grids FINE / COARSE      numerical grids over logit kappa; the likelihood has local maxima, so kappa is profiled before the free fit
  simulation design (E=160, T=3-6, 2-6 rungs, psi=0.045, q=0.01, P0v=0.01, P0mu=1e-4, kappa=0.15, omega=0.004, activity)   the shape of the real HPC panel
                                   (158 events, 3 days per event, 2 rungs per event-day, psi about 0.048); q, P0v, omega and the lognormal
                                   activity are simulation inputs only

Writes data/analysis/results/kalman_{params,naive,coverage}.csv and kalman_summary.md (kalman_boot.csv with --full-report; results_close/ with
--day close). --synthetic writes kalman_synthetic.csv.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit, ndtr, ndtri
from scipy.stats import chi2

ROOT = Path(__file__).resolve().parents[2]
NEWS = Path("data/news")
A = Path("data/analysis")
TEST_START = pd.Timestamp("2026-08-28")
SEED = 0
BOOT = 199
A_MAX, A_MIN = 27.0, -12.0
FINE = (-8, -6, -4, -3, -2, -1, 0, 1, 2, 3, 4, 6, 8, 12, 18, A_MAX)
COARSE = (-1, 2, 5, A_MAX)
NULLGRID = (0, 3, A_MAX)
BOX = [(A_MIN, A_MAX), (-5, 5), (-9, -1), (-8, 0), (-14, 2), (-14, 2), (-14, 2)]  # logit kappa, beta, log omega, log psi, log q, log P0v, log P0mu
PDF = lambda x: np.exp(-x ** 2 / 2) / np.sqrt(2 * np.pi)


def _load(rel):
    spec = importlib.util.spec_from_file_location(Path(rel).stem + "_mod", ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---------------------------------------------------------------- panel arrays from rung-level inputs
def make_panel(I, both=False):
    """I: padded arrays. Rung level (E,T,R; nan = absent): lnK, P1 (price at the end of the step, nan unless the rung has a row), P0 (last
    trade before the step), fresh0 (row at t-1 too), touch (bool), sgn (probit sign: +1 close / down barrier, -1 up barrier). Step level
    (E,T): s1, s0 (stock sigma sqrt(tau) at end / start), xs, xs0 (x* at end / start), n, news, dsess (sessions since the previous step),
    day, inwin; optional istest, viol."""
    ref = I["xs"][:, :1]
    lnK = I["lnK"] - ref[:, :, None]
    p, f0 = I["P1"], I["fresh0"]
    tch, zs = I.get("touch", np.zeros(p.shape, bool)), I.get("sgn", np.ones(p.shape))
    u = np.isfinite(p) & (f0 if both else True)
    c = np.where(tch, 2.0, 1.0)  # a touch price is twice a tail probability
    os_ = np.where(tch, -zs, 1.0)  # h = c Phi(os (mu - lnK) / s): close +, up barrier +, down barrier -
    zval = lambda P, v: np.where(tch, ndtri(1 - np.where(v, P, 0.5) / 2), ndtri(np.where(v, P, 0.5)))

    # per-step probit regression zs z = a + b ln K, weights (c phi)^2 = price sensitivity^2: slope -1/s, mu = a s, residuals in price units
    z = zval(p, u)
    w = np.where(u, (c * PDF(z)) ** 2, 0.0)
    x, y = np.where(u, lnK, 0.0), zs * z
    Sw, Sx, Sy, Sxx, Sxy, Syy = w.sum(2), (w * x).sum(2), (w * y).sum(2), (w * x * x).sum(2), (w * x * y).sum(2), (w * y * y).sum(2)
    k = u.sum(2)
    den = Sw * Sxx - Sx ** 2
    with np.errstate(all="ignore"):
        b = (Sw * Sxy - Sx * Sy) / den
        s_hat = np.clip(-1 / b, 0.1 * I["s1"], 10 * I["s1"])
        ok = (k >= 2) & (den > 1e-9 * Sw * Sxx) & (b < 0)
        rss = Syy - Sy ** 2 / Sw - b ** 2 * den / Sw
        lr = np.where(ok & I["inwin"], np.log(s_hat / I["s1"]), np.nan)  # per-step log(sigma_Polymarket / sigma_stock)
    r3 = (k >= 3) & ok
    psi0 = float(np.sqrt(rss[r3].sum() / (k[r3] - 2).sum())) if r3.any() else np.nan
    has_lr = np.isfinite(lr).any()
    gmed = float(np.nanmedian(lr)) if has_lr else 0.0  # no fitted step at all: the stock vol
    with np.errstate(all="ignore"), np.testing.suppress_warnings() as sup:
        sup.filter(RuntimeWarning)
        v0 = np.where(np.isfinite(lr).any(1), np.nanmedian(lr, axis=1), gmed)
    pv0 = float(np.nanvar(lr)) if has_lr and np.isfinite(lr).sum() > 1 else 1.0
    ds = I["dsess"][:, 1:]
    dl = lr[:, 1:] - lr[:, :-1]
    pair = np.isfinite(dl) & (ds > 0)
    q0 = float(np.mean(dl[pair] ** 2 / ds[pair])) if pair.any() else pv0
    s1n = np.where(ok, s_hat, np.exp(gmed) * I["s1"])  # plug-in scale: naive mu_hat only
    s0n = s1n * I["s0"] / I["s1"]

    def gls(P, s, v):
        zz = zval(P, v)
        ww = np.where(v, (c * PDF(zz)) ** 2 / s[:, :, None] ** 2, 0.0)
        mm = np.where(v, lnK + zs * s[:, :, None] * zz, 0.0)
        return ww.sum(2), (ww * mm).sum(2)

    (G1, A1), (G0, A0) = gls(p, s1n, u), gls(I["P0"], s0n, np.isfinite(I["P0"]) & u)
    with np.errstate(all="ignore"):
        mu1, mu0 = np.where(G1 > 0, A1 / G1, np.nan), np.where(G0 > 0, A0 / G0, np.nan)
    first = np.minimum(np.argmax(k > 0, axis=1), k.shape[1] - 1)
    E = len(k)
    gap0 = mu1[np.arange(E), first] - (I["xs0"] - ref)[np.arange(E), first]  # first-step GLS mu against the fair value at its start
    pm0 = float(np.nanmean(gap0 ** 2)) if np.isfinite(gap0).any() else 1.0
    return dict(E=E, T=k.shape[1], p=np.where(u, p, 0.0), u=u, lnK=lnK, os=os_, c=c, k=k, s=I["s1"], n=I["n"].astype(float), xs=I["xs"] - ref,
                xs0=I["xs0"] - ref, news=np.nan_to_num(I["news"]), dsess=I["dsess"], p0=I["P0"], s_start=I["s0"], wgt=I.get("wgt", np.ones(p.shape)), wt=I["inwin"].astype(float), day=I["day"], first=first, mu1=mu1,
                mu0=mu0, pm0=pm0, v0=v0, pv0=pv0, q0=q0, psi0=psi0, s_ok=ok, s_hat=s_hat, s_stock=I["s1"],
                istest=I.get("istest", np.zeros(k.shape, bool)), viol=I.get("viol", np.zeros(k.shape, bool)))


# ---------------------------------------------------------------- extended Kalman filter, prediction-error likelihood
def lin(p, u, lnK, os_, c, s0, m, v):
    """Linearize h at (m, v) (E,): k, M = sum H H', b = sum H r, U = sum r^2 over the rungs (E,R), unit psi. s = exp(v) s0 (E,)."""
    s = s0 * np.exp(v)
    arg = os_ * (m[:, None] - lnK) / s[:, None]
    ph = PDF(arg)
    Hm, Hv = np.where(u, c * os_ * ph / s[:, None], 0.0), np.where(u, -c * ph * arg, 0.0)  # d arg / d v = -arg
    r = np.where(u, p - c * ndtr(arg), 0.0)
    return u.sum(1), (Hm * Hm).sum(1), (Hm * Hv).sum(1), (Hv * Hv).sum(1), (Hm * r).sum(1), (Hv * r).sum(1), (r * r).sum(1)


def loglik(th, P, wt=None, trace=None):
    """Weighted sum of one-step log-likelihood terms; th = (logit kappa, beta, log omega, log psi, log q, log P0v, log P0mu). 2-D EKF over (mu, v)."""
    a, beta, lw, lp, lq, lpv, lpm = th
    wt = P["wt"] if wt is None else wt
    kt = -np.expm1(P["n"] * np.log1p(-expit(a)))
    Q, psi2, q, Pv, Pm = np.exp(2 * lw) * P["n"], np.exp(2 * lp), np.exp(lq), np.exp(lpv), np.exp(lpm)
    v0, E = P["v0"], P["E"]
    mu, v, V11, V12, V22 = np.zeros(E), v0.copy(), np.ones(E), np.zeros(E), np.full(E, Pv)
    ll = np.zeros((E, P["T"]))
    for t in range(P["T"]):
        fst = P["first"] == t  # prior at the event's first observed step: mu ~ N(x*_0, P0mu), v ~ N(v0, P0v)
        mu, v = np.where(fst, P["xs0"][:, t], mu), np.where(fst, v0, v)
        V11, V12, V22 = np.where(fst, Pm, V11), np.where(fst, 0.0, V12), np.where(fst, Pv, V22)
        kk = kt[:, t]
        muP = mu + kk * (P["xs"][:, t] - mu) + beta * P["news"][:, t]
        S11, S12, S22 = (1 - kk) ** 2 * V11 + Q[:, t], (1 - kk) * V12, V22 + q * P["dsess"][:, t]
        k, M11, M12, M22, b1, b2, U = lin(P["p"][:, t], P["u"][:, t], P["lnK"][:, t], P["os"][:, t], P["c"][:, t], P["s"][:, t], muP, v)
        M11, M12, M22, b1, b2, U = M11 / psi2, M12 / psi2, M22 / psi2, b1 / psi2, b2 / psi2, U / psi2
        has = k > 0
        D11, D12, D21, D22 = 1 + S11 * M11 + S12 * M12, S11 * M12 + S12 * M22, S12 * M11 + S22 * M12, 1 + S12 * M12 + S22 * M22
        dD = np.maximum(D11 * D22 - D12 * D21, 1.0)  # det(I + S M) >= 1 for PSD S, M
        P11, P12, P22 = (D22 * S11 - D12 * S12) / dD, 0.5 * ((D22 * S12 - D12 * S22) + (D11 * S12 - D21 * S11)) / dD, (D11 * S22 - D21 * S12) / dD  # symmetrized
        quad = b1 ** 2 * P11 + 2 * b1 * b2 * P12 + b2 ** 2 * P22
        ll[:, t] = np.where(has, -0.5 * (k * (np.log(2 * np.pi) + 2 * lp) + np.log(dD) + U - quad), 0.0)
        mu, v = np.where(has, muP + P11 * b1 + P12 * b2, muP), np.where(has, v + P12 * b1 + P22 * b2, v)
        V11, V12, V22 = np.where(has, P11, S11), np.where(has, P12, S12), np.where(has, P22, S22)
        if trace is not None:  # debugging: per-step state and intermediate terms, (E,) each
            for name, x in dict(ll=ll[:, t], pred_mu=muP, pred_v=v, S11=S11, S12=S12, S22=S22, dD=dD, M11=M11, M22=M22, mu=mu, v=v, V11=V11, V12=V12, V22=V22).items():
                trace.setdefault(name, []).append(np.asarray(x))
    return float(np.where(wt > 0, wt * ll, 0.0).sum())  # NaN-safe: a zero-weight cell never enters


def starts(P, wt):
    """Data-derived start values (see the module docstring)."""
    nv = naive({**P, "wt": wt})
    nmed = float(np.median(P["n"][(wt > 0) & (P["k"] > 0)]))
    c = np.clip(nv.get("c", 0.5), 1e-3, 1 - 1e-3)  # numerical: keep the logit finite
    kap = 1 - (1 - c) ** (1 / nmed)
    om = nv.get("sd", 0.01) / np.sqrt(nmed)
    return np.array([np.log(kap / (1 - kap)), 0.0, np.log(om), np.log(P["psi0"] if np.isfinite(P["psi0"]) else 0.05), np.log(P["q0"]), np.log(P["pv0"]), np.log(P["pm0"])])


def fit(P, news=False, fix_a=None, x0=None, wt=None, fix_b=None):
    """ML over logit kappa (unless fix_a), beta (if news), log omega, log psi, log q, log P0v, log P0mu. Returns dict(th, ll)."""
    wt = P["wt"] if wt is None else wt
    free = [i for i in range(7) if (i != 0 or fix_a is None) and (i != 1 or (news and fix_b is None))]
    th0 = starts(P, wt) if x0 is None else np.array(x0, float)
    th0[1] = fix_b if fix_b is not None else (th0[1] if news else 0.0)
    th0[0] = th0[0] if fix_a is None else fix_a
    th0 = np.clip(th0, [b[0] for b in BOX], [b[1] for b in BOX])

    def obj(x):
        th = th0.copy()
        th[free] = x
        f = -loglik(th, P, wt)
        return f if np.isfinite(f) else 1e30  # numerical sentinel: a non-finite likelihood is a very bad point
    r = minimize(obj, th0[free], method="L-BFGS-B", bounds=[BOX[i] for i in free], options=dict(maxiter=300, ftol=1e-11, eps=1e-6))
    th = th0.copy()
    th[free] = r.x
    return dict(th=th, ll=-r.fun)


def fit_global(P, news=False, grid=COARSE, wt=None):
    """Profile kappa on a grid, polish the best point with kappa free. Returns the fit and the profile log-likelihood (last point: kappa = 1)."""
    fits, x0 = [], None
    for g in grid:
        fits.append(fit(P, news, fix_a=g, x0=x0, wt=wt))
        x0 = fits[-1]["th"]
    lls = np.array([f["ll"] if np.isfinite(f["ll"]) else -np.inf for f in fits])  # np.argmax would pick a NaN
    best = fits[int(np.argmax(lls))]
    f = fit(P, news, x0=best["th"], wt=wt)
    return (f if f["ll"] >= best["ll"] else best), np.array(grid, float), lls


def profile_ci(f, grid, lls):
    """95% interval for kappa from the profile (linear interpolation in logit, chi2_1 cutoff 3.84; the grid end if never crossed)."""
    dev, ah = np.maximum(0.0, 2 * (f["ll"] - lls)), f["th"][0]

    def cross(order, end):
        prev = None
        for j in order:
            if dev[j] > 3.84:
                return grid[j] if prev is None else grid[prev] + (3.84 - dev[prev]) / (dev[j] - dev[prev]) * (grid[j] - grid[prev])
            prev = j
        return end
    return expit(cross(np.where(grid < ah)[0][::-1], grid[0])), expit(cross(np.where(grid > ah)[0], A_MAX))


def beta_inference(P, f, wt, news_sd):
    """LR test of beta = 0 (chi2_1) and a profile-likelihood 95% interval for beta: the grid is beta_hat + {+-1, ..., +-4} se, se = |beta_hat| / sqrt(LR)."""
    f0 = max(fit(P, False, x0=np.r_[f["th"][0], 0.0, f["th"][2:]], wt=wt), fit_global(P, False, FINE, wt)[0], key=lambda r: r["ll"])  # best of: refit from the estimate, FINE grid
    lr = max(0.0, 2 * (f["ll"] - f0["ll"]))
    b = f["th"][1]
    se = min(abs(b) / np.sqrt(max(lr, 1e-12)), BOX[1][1] - BOX[1][0])
    grid = np.unique(np.clip(b + se * np.array([-4, -3, -2, -1, 0, 1, 2, 3, 4]), *BOX[1]))
    dev = np.array([max(0.0, 2 * (f["ll"] - fit(P, True, fix_b=g, x0=f["th"], wt=wt)["ll"])) for g in grid])

    def cross(order, end):
        prev = None
        for j in order:
            if dev[j] > 3.84:
                return grid[j] if prev is None else grid[prev] + (3.84 - dev[prev]) / (dev[j] - dev[prev]) * (grid[j] - grid[prev])
            prev = j
        return end
    lo, hi = cross(np.where(grid < b)[0][::-1], np.nan), cross(np.where(grid > b)[0], np.nan)  # nan: the profile never crossed 3.84 on that side
    flat = lr < 1e-6 or not np.isfinite(lo) or not np.isfinite(hi) or lo <= BOX[1][0] + 1e-6 or hi >= BOX[1][1] - 1e-6  # flat profile: beta not identified
    return dict(lr=lr, p=float(chi2.sf(lr, 1)), lo=lo, hi=hi, sd=news_sd, flat=flat)


def closure(kappa, n):
    return 1 - (1 - kappa) ** n


def half_life(kappa):
    return np.log(0.5) / np.log1p(-kappa) if kappa < 1 - 1e-9 else 0.0


# ---------------------------------------------------------------- naive regression (no filter)
def ols_cl(X, y, cl):
    """OLS with intercept, day-cluster SE; slopes, their SEs, residual sd."""
    X = np.c_[np.ones(len(y)), X]
    XtXi = np.linalg.inv(X.T @ X)
    b = XtXi @ X.T @ y
    e = y - X @ b
    G = pd.DataFrame(X * e[:, None]).groupby(np.asarray(cl)).sum().to_numpy()
    return b[1:], np.sqrt(np.diag(XtXi @ (G.T @ G) @ XtXi))[1:], e.std()


def naive(P):
    ok = (P["wt"] > 0) & np.isfinite(P["mu0"]) & np.isfinite(P["mu1"])
    if ok.sum() < 10:
        return dict(n=int(ok.sum()))
    dy, cl = (P["mu1"] - P["mu0"])[ok], P["day"][ok]
    c, cs, sd = ols_cl((P["xs"] - P["mu0"])[ok], dy, cl)
    b, bs, _ = ols_cl(np.c_[(P["xs"] - P["xs0"])[ok], (P["xs0"] - P["mu0"])[ok]], dy, cl)
    return dict(n=int(ok.sum()), c=c[0], c_se=cs[0], sd=sd, b1=b[0], b2=b[1], b2_se=bs[1])


# ---------------------------------------------------------------- simulation with known theta
def resim(I, th, rng, miss=0.0, v0=None):
    """Redraw (mu, v) and the prices of the rungs that have a row in I under th; same design. v0: per-event start of the log ratio."""
    a, beta, lw, lp, lq, lpv, lpm = th
    E, T, R = I["P1"].shape
    pres = np.isfinite(I["P1"])
    tch, zs = I.get("touch", np.zeros((E, T, R), bool)), I.get("sgn", np.ones((E, T, R)))
    c, os_ = np.where(tch, 2.0, 1.0), np.where(tch, -zs, 1.0)
    kt = -np.expm1(I["n"] * np.log1p(-expit(a)))
    mu, P1 = I["xs0"][:, 0] + np.exp(lpm / 2) * rng.standard_normal(E), np.full((E, T, R), np.nan)
    v = (np.zeros(E) if v0 is None else v0) + np.exp(lpv / 2) * rng.standard_normal(E)
    for t in range(T):
        mu = mu + kt[:, t] * (I["xs"][:, t] - mu) + beta * np.nan_to_num(I["news"][:, t]) + np.exp(lw) * np.sqrt(I["n"][:, t]) * rng.standard_normal(E)
        v = v + np.sqrt(np.exp(lq) * I["dsess"][:, t]) * rng.standard_normal(E)
        h = c[:, t] * ndtr(os_[:, t] * (mu[:, None] - I["lnK"][:, t]) / (I["s1"][:, t] * np.exp(v))[:, None])
        P1[:, t] = np.clip(h + np.exp(lp) * rng.standard_normal((E, R)), 0.001, 0.999)  # the pipeline's clip
    P1 = np.where(pres, P1, np.nan)
    if miss:
        P1 = np.where(rng.random(P1.shape) < miss, np.nan, P1)
    return {**I, "P1": P1, "P0": np.full_like(P1, np.nan), "fresh0": np.zeros((E, T, R), bool)}


def simulate(rng, E=160, T=6, kappa=0.15, omega=0.004, beta=0.0, psi=0.045, q=0.01, pv=0.01, pm=1e-4, miss=0.0, news_sd=1.0, rungs=(2, 6)):
    """Panel shaped like the real one: E events of 3 to T steps, rungs[0] to rungs[1] rungs, lognormal rung intensities times a common lognormal
    activity (zero-trade rung-days, fat-tailed counts n_t), a random-walk scale v, stale carried prices for the naive fit. kappa = 1: efficient."""
    R, dt = rungs[1], 1 / 252
    sig, tau0 = rng.uniform(0.25, 0.6, E), rng.uniform(40, 90, E) / 252
    tau = tau0[:, None] - dt * np.arange(T + 1)[None, :]
    ss = sig[:, None] * np.sqrt(tau)
    lnS = np.cumsum(np.c_[np.zeros(E), sig[:, None] * np.sqrt(dt) * rng.standard_normal((E, T))], axis=1)
    xs_all = lnS - 0.5 * sig[:, None] ** 2 * tau
    length = rng.integers(3, T + 1, E)
    valid = np.arange(T)[None, :] < length[:, None]
    keep = np.argsort(np.argsort(rng.random((E, R)), 1), 1) < rng.integers(rungs[0], rungs[1] + 1, E)[:, None]
    lnK = xs_all[:, :1] + ss[:, :1] * np.linspace(-1.8, 1.8, R)[None, :] * rng.uniform(0.7, 1.3, (E, R))
    cnt = rng.poisson(np.exp(rng.normal(-0.7, 1.0, (E, R)))[:, None, :] * np.exp(rng.normal(0, 0.8, (E, T)))[:, :, None]) * keep[:, None, :] * valid[:, :, None]
    cnt[:, 0] = np.maximum(cnt[:, 0], keep * (cnt[:, 0].sum(1, keepdims=True) == 0))  # every event trades at its first step
    I = dict(lnK=np.broadcast_to(lnK[:, None, :], (E, T, R)).copy(), P1=np.where(cnt > 0, 0.5, np.nan), s1=ss[:, 1:], s0=ss[:, :-1], xs=xs_all[:, 1:],
             xs0=xs_all[:, :-1], n=cnt.sum(2), news=rng.standard_normal((E, T)) * news_sd * (sig[:, None] * np.sqrt(dt)), dsess=np.ones((E, T)),
             day=np.broadcast_to(np.arange(T), (E, T)), inwin=valid)
    I = resim(I, np.array([np.log(kappa / (1 - kappa)) if kappa < 1 else A_MAX, beta, np.log(omega), np.log(psi), np.log(q), np.log(pv), np.log(pm)]), rng, miss)
    fresh = np.isfinite(I["P1"])
    last, P0, f0 = np.full((E, R), np.nan), np.full_like(I["P1"], np.nan), np.zeros((E, T, R), bool)
    for t in range(T):
        P0[:, t], f0[:, t] = last, fresh[:, t - 1] if t else False
        last = np.where(fresh[:, t], I["P1"][:, t], last)
    return {**I, "P0": P0, "fresh0": f0}


def lr_pvalue(I, P, news, f, wt, rng, B=BOOT):
    """LR of kappa = 1 and its parametric-bootstrap p-value (the boundary makes the chi2 mixture unreliable at this noise level)."""
    f1 = fit(P, news, fix_a=A_MAX, x0=f["th"], wt=wt)
    lr = max(0.0, 2 * (f["ll"] - f1["ll"]))
    lrb = []
    for _ in range(B):
        Pb = make_panel(resim(I, f1["th"], rng, v0=P["v0"]))
        fb, _, lls = fit_global(Pb, news, NULLGRID, wt)
        lrb.append(max(0.0, 2 * (fb["ll"] - lls[-1])))
    return lr, (1 + np.sum(np.array(lrb) >= lr)) / (B + 1)


def one_dataset(args):
    """Free fit, parametric-bootstrap LR test of kappa = 1 (B = pb draws, 0 = skip), beta = 0 restriction, naive regression on one dataset."""
    seed, kw, pb = args
    use_news = kw.get("use_news", False)
    rng = np.random.default_rng(seed)
    I = simulate(rng, **{k: v for k, v in kw.items() if k != "use_news"})
    P = make_panel(I)
    f, grid, lls = fit_global(P, use_news)
    pos = I["n"][I["n"] > 0]  # closure is defined on steps with a trade
    out = dict(kappa=expit(f["th"][0]), beta=f["th"][1], psi=np.exp(f["th"][3]), q=np.exp(f["th"][4]), lr_kappa1=max(0.0, 2 * (f["ll"] - lls[-1])),
               closure=float(np.mean(closure(expit(f["th"][0]), pos))), true_closure=float(np.mean(closure(kw["kappa"], pos))))
    if pb:
        out["p_kappa1"] = lr_pvalue(I, P, use_news, f, P["wt"], rng, pb)[1]
    if use_news:
        out["lr_beta0"] = max(0.0, 2 * (f["ll"] - fit_global(P, False)[0]["ll"]))
    return {**out, **{f"naive_{k}": v for k, v in naive(P).items()}}


def pmap(fn, items, workers):
    with ProcessPoolExecutor(workers, mp_context=get_context("fork")) as ex:
        return list(ex.map(fn, items, chunksize=max(1, len(items) // (workers * 4))))


SCENARIOS = {  # name: (simulate kwargs, bootstrap draws for the kappa = 1 p-value, 0 = none)
    "efficient": (dict(kappa=1.0), 99),  # size of the parametric-bootstrap test
    "slow": (dict(kappa=0.15), 99),  # same-day closure about 0.6 at the median trade count: power
    "slow_miss70": (dict(kappa=0.15, miss=0.7), 0),
    **{f"beta{b}": (dict(kappa=0.5, beta=b, use_news=True), 0) for b in (0.0, 0.25, 0.5, 1.0)},  # power curve in beta (xi per unit score)
}


def validate(reps=200, workers=8):
    """Bias, RMSE, size and power per scenario; reject_kappa1_pb at the 5% level, reject_kappa1_chi2 uses the boundary cutoff 2.706."""
    rows = []
    for j, (name, (kw, pb)) in enumerate(SCENARIOS.items()):
        r = pd.DataFrame(pmap(one_dataset, [(SEED * 100003 + 10007 * j + i, kw, pb) for i in range(reps // 2 if pb else reps)], workers))  # B refits per dataset
        d = r["closure"] - r["true_closure"]
        row = dict(scenario=name, reps=len(r), true_kappa=kw["kappa"], true_closure=r["true_closure"].mean(), closure_bias=d.mean(), closure_rmse=np.sqrt((d ** 2).mean()),
                   kappa_bias=(r["kappa"] - kw["kappa"]).mean(), kappa_rmse=np.sqrt(((r["kappa"] - kw["kappa"]) ** 2).mean()), psi_hat=r["psi"].mean(), q_hat=r["q"].mean(),
                   reject_kappa1_chi2=(r["lr_kappa1"] > 2.706).mean(), naive_c=r["naive_c"].mean(),
                   naive_c_reject1=((r["naive_c"] - 1).abs() > 1.96 * r["naive_c_se"]).mean())
        if pb:
            row["reject_kappa1_pb"] = (r["p_kappa1"] < 0.05).mean()
        if kw.get("use_news"):
            row.update(beta_true=kw["beta"], beta_bias=(r["beta"] - kw["beta"]).mean(), beta_rmse=np.sqrt(((r["beta"] - kw["beta"]) ** 2).mean()),
                       reject_beta0=(r["lr_beta0"] > 3.84).mean())
        rows.append(row)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- trading test
HALF_SPREAD = 0.0089  # half-spread per side in price units, from the bounce regression on HPC trades (coordinator's measurement)


def trade_test(P, st, th):
    """Out-of-sample trading test on test-window steps. th is fitted on the TRAIN window only; the filter runs on all steps, but each window's signal uses
    only what is known at t0: the filtered mu and v after the previous step (the event's prior x*_0 at its first step) and the fair value x*_0 = ln S0 - sigma^2 tau0 / 2.
    Per rung with a row and a last price p0 before t0: signal A (primary) = h(x*_0) - h(mu_pred), the filter's predicted price move; signal B = h(x*_0) - p0, the
    model price at the fair value against the observed price. Buy YES when the signal > 0 (return (p1 - p0) / p0), else buy NO (return (p0 - p1) / (1 - p0)); net of
    2 HALF_SPREAD (entry and exit) in price units. Dollar-weighted across the rungs of a company-day (weights = xi_contracts weight), equal-weighted across company-days per day."""
    tr = {}
    loglik(th, P, np.zeros_like(P["wt"]), tr)
    mu, v = (np.stack(tr[k], axis=1) for k in ("mu", "v"))
    E, T = P["E"], P["T"]
    mp, vp = np.c_[np.zeros(E), mu[:, :-1]], np.c_[np.zeros(E), v[:, :-1]]
    fst = P["first"][:, None] == np.arange(T)[None, :]
    mp, vp = np.where(fst, P["xs0"], mp), np.where(fst, P["v0"][:, None], vp)  # the prior at an event's first step
    s = (P["s_start"] * np.exp(vp))[:, :, None]
    h = lambda x: P["c"] * ndtr(P["os"] * (x[:, :, None] - P["lnK"]) / s)
    p0, p1 = np.clip(P["p0"], 0.001, 0.999), P["p"]
    ok = P["u"] & np.isfinite(P["p0"]) & (P["istest"] & (P["wt"] > 0))[:, :, None]
    rows = []
    for name, sig in (("filter_signal", h(P["xs0"]) - h(mp)), ("price_signal", h(P["xs0"]) - p0)):
        buy = sig > 0
        for cost_name, cost in (("gross", 0.0), ("net_2_half_spreads", 2 * HALF_SPREAD), ("net_1_half_spread", HALF_SPREAD)):
            ret = np.where(buy, (p1 - p0 - cost) / p0, (p0 - p1 - cost) / (1 - p0))
            e, t, r = np.where(ok & np.isfinite(ret) & (sig != 0))
            d = pd.DataFrame(dict(company=st.loc[list(zip(e, t)), "company_id"].to_numpy(), day=st.loc[list(zip(e, t)), "day"].to_numpy(), ret=ret[e, t, r], w=P["wgt"][e, t, r]))
            d = d[d["w"] > 0]
            cd = d.groupby(["company", "day"]).apply(lambda g: np.average(g["ret"], weights=g["w"]), include_groups=False)
            daily = cd.groupby(level="day").mean()
            rows.append(dict(signal=name, cost=cost_name, days=len(daily), company_days=len(cd), mean=daily.mean(), sd=daily.std(ddof=1), sharpe_daily=daily.mean() / daily.std(ddof=1),
                             sharpe_annual=daily.mean() / daily.std(ddof=1) * np.sqrt(252), rungs=len(d)))
            if cost_name == "net_2_half_spreads":
                daily.rename(f"{name}_net").to_csv(A / "results" / f"kalman_trade_daily_{name}.csv")
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- real data
def trade_counts(cond_ev, bnd, index):
    """n_t (HPC): trades on the conditions of each event (cond_ev: condition_id -> ev) in [start, end) of each step (bnd indexed by ev, t)."""
    ts = {}
    for f in sorted(Path("data/polymarket/trades").glob("contract_type=*/year=*/month=*/part-*.parquet")):
        t = pd.read_parquet(f, columns=["market_id", "ts_s"])
        if not t.empty and t["market_id"].iat[0] in cond_ev.index:
            ts.setdefault(t["market_id"].iat[0], []).append(t["ts_s"].to_numpy())
    n = pd.Series(0.0, index=index)
    for c, v in ts.items():
        v, ev = np.sort(np.concatenate(v)), cond_ev[c]
        b = bnd.loc[ev]
        n.loc[ev] = n.loc[ev].to_numpy() + np.searchsorted(v, b["end"].to_numpy(), "left") - np.searchsorted(v, b["start"].to_numpy(), "left")
    return n.clip(lower=1.0)  # a step exists only because a rung traded in its own window


def event_conditions(R13, sess, ev_of, touch):
    """condition_id -> ev for every close (with touch: barrier) contract of the pipeline's market table; ev_of: (company, E) -> ev."""
    mk = pd.read_parquet("data/polymarket/contracts/markets.parquet")
    if "condition_id" not in mk.columns:
        mk = mk.reset_index()
    mk = mk[mk["excluded_reason"].isna() & mk["contract_type"].isin(R13.STRIKE_TYPES) & mk["direction"].isin(["above", "below"]) & (mk["strike_lo"] > 0)
            & mk["scheduled_end_ts_utc"].notna()]
    bar = (mk["contract_type"] == "barrier_ladder") | mk["question"].map(lambda q: bool(R13.HIT.search(str(q))))  # as 13_reaction.py
    mk = mk[bar if touch else ~bar]
    E = np.round(R13.trading_time(pd.to_datetime(mk["scheduled_end_ts_utc"], utc=True).astype("int64").to_numpy() // 10**9, sess), 3)
    ev = pd.Series([ev_of.get(k) for k in zip(mk["company_id"], E)], index=mk["condition_id"].to_numpy())
    return ev.dropna().astype(int)


def build_inputs(close, touch):
    """xi_contracts rows -> padded arrays for make_panel, coverage rows, and source flags."""
    R13, L18 = _load("scripts/ingest/13_reaction.py"), _load("scripts/analysis/18_ladder.py")
    sfx = "_close" if close else ""
    xc = pd.read_parquet(NEWS / f"xi_contracts{sfx}.parquet")
    xc = xc[xc["kind"].isin(["up", "down"] if touch else ["close"])].copy()
    xc["day"] = pd.to_datetime(xc["day"]).dt.normalize()
    pf = Path("data/stocks/prices.parquet")
    pf = pf if pf.exists() else Path("data/stocks/daily_prices.parquet")  # local fallback
    px = pd.read_parquet(pf, columns=["company_id", "date", "adj_close"])
    px["date"] = pd.to_datetime(px["date"]).astype("datetime64[ns]")
    sess = pd.DatetimeIndex(np.sort(px["date"].unique()))
    xc = pd.merge_asof(xc.sort_values("day"), L18.ewma_vol(px).sort_values("date"), left_on="day", right_on="date", by="company_id",
                       tolerance=pd.Timedelta(days=5))  # a sigma at most a long weekend old
    cov = [("rows used (" + ("touch" if touch else "close") + ")", len(xc))]
    xc = xc[xc["sig"].notna()]
    cov.append(("with a stock vol", len(xc)))
    nsess = sess.searchsorted(xc["day"]) + 1 if close else sess.searchsorted(xc["day"] + pd.Timedelta(days=1))  # sessions elapsed at t0
    xc["E"] = np.round(xc["tau0"] * 252 + nsess, 3)
    isT = xc["kind"] != "close"
    xc["P1"], xc["P0"] = (np.where(isT, xc[c], np.where(xc["below"], 1 - xc[c], xc[c])) for c in ("p1", "p0"))  # a touch price is not flipped
    xc = xc.sort_values("weight", ascending=False).drop_duplicates(["company_id", "day", "E", "kind", "strike"]).sort_values(["company_id", "E", "day"])
    xc["ev"] = xc.groupby(["company_id", "E"]).ngroup()
    xc["t"] = xc.groupby("ev")["day"].rank(method="dense").astype(int) - 1
    xc["r"] = xc.assign(g=xc.groupby(["ev", "kind", "strike"]).ngroup()).groupby("ev")["g"].rank(method="dense").astype(int) - 1
    key = set(zip(xc["ev"], xc["r"], xc["t"]))
    xc["fresh0"] = [(e, r, t - 1) in key for e, r, t in zip(xc["ev"], xc["r"], xc["t"])]
    cov += [("events", int(xc["ev"].nunique())), ("steps (event-days)", int(xc.groupby(["ev", "t"]).ngroups)), ("rung rows", len(xc)),
            ("steps on test days", int(xc[xc["day"] >= TEST_START].groupby(["ev", "t"]).ngroups))]
    cl = xc[xc["kind"] == "close"].sort_values(["ev", "t", "strike"])  # strike-order (no-arbitrage) violation: P rises with the strike
    viol = (cl.groupby(["ev", "t"])["P1"].diff() > 0).groupby([cl["ev"], cl["t"]]).any()
    st = xc.groupby(["ev", "t"]).agg(day=("day", "first"), sig=("sig", "first"), tau0=("tau0", "first"), tau1=("tau1", "first"), dt=("dt", "first"),
                                     S0=("S0", "first"), S1=("S1", "first"), n=("r", "size"), company_id=("company_id", "first"))
    st["n"] = st["n"].astype(float)
    st["s1"], st["s0"] = st["sig"] * np.sqrt(st["tau1"]), st["sig"] * np.sqrt(st["tau0"])
    st["xs"], st["xs0"] = (np.log(st[S]) - 0.5 * st["sig"] ** 2 * st[tau] for S, tau in (("S1", "tau1"), ("S0", "tau0")))
    st["dsess"] = (-st.groupby(level="ev")["tau1"].diff() * 252).fillna(0.0).clip(lower=0.0)  # sessions since the previous step's end
    if close:  # window bounds as 13_reaction.py; a step's interval starts at the previous step's end
        t0, t1 = R13.et_ts(st["day"], 16), R13.et_ts(sess[np.minimum(sess.searchsorted(st["day"]) + 1, len(sess) - 1)], 16)
    else:
        t0 = R13.et_ts(st["day"] + pd.Timedelta(days=1), 0)
        t1 = t0 + R13.DAY
    bnd = pd.DataFrame({"start": t0, "end": t1}, index=st.index)
    bnd["start"] = bnd["end"].groupby(level="ev").shift(1).fillna(bnd["start"])
    n_src = "rung count (fallback, lower bound)"
    if list(Path("data/polymarket/trades").glob("contract_type=*/year=*/month=*/part-*.parquet")) and Path("data/polymarket/contracts/markets.parquet").exists():
        ev_of = xc.drop_duplicates("ev").set_index(["company_id", "E"])["ev"].to_dict()
        st["n"], n_src = trade_counts(event_conditions(R13, sess, ev_of, touch), bnd, st.index), "trade counts"
    st["news"], news_src, rc = 0.0, "omitted (no ridge_check parquet)", A / f"ridge_check{sfx}.parquet"
    if rc.exists():
        ck = pd.read_parquet(rc)
        sh = ck[(ck["predictor"] == "u") & (ck["target"] == "y_xi")][["company_id", "day", "yhat"]]
        sh["day"] = pd.to_datetime(sh["day"]).dt.normalize()
        m = st.reset_index().merge(sh, on=["company_id", "day"], how="left").set_index(["ev", "t"])
        st["news"] = (m["yhat"].fillna(0.0) * st["sig"] * np.sqrt(st["dt"])).where(st["day"] >= TEST_START, 0.0)
        news_src = f"s_hat from {rc}"
    E, T, Rn = int(xc["ev"].max()) + 1, int(xc["t"].max()) + 1, int(xc["r"].max()) + 1
    idx = (xc["ev"].to_numpy(), xc["t"].to_numpy(), xc["r"].to_numpy())
    I = {k: np.full((E, T, Rn), np.nan) for k in ("P1", "P0")}
    I["fresh0"] = np.zeros((E, T, Rn), bool)
    I["P1"][idx], I["P0"][idx], I["fresh0"][idx] = xc["P1"], xc["P0"], xc["fresh0"]
    I["wgt"] = np.zeros((E, T, Rn))
    I["wgt"][idx] = xc["weight"]  # dollars traded in the 24 h before t0 (13_reaction.py), the pipeline's portfolio weight
    kf, sf, tf = np.full((E, Rn), np.nan), np.ones((E, Rn)), np.zeros((E, Rn), bool)  # a rung keeps strike and type at every step, traded or not
    kf[idx[0], idx[2]], sf[idx[0], idx[2]], tf[idx[0], idx[2]] = np.log(xc["strike"]), np.where(xc["kind"] == "up", -1.0, 1.0), xc["kind"] != "close"
    for name, a in (("lnK", kf), ("sgn", sf), ("touch", tf)):
        I[name] = np.broadcast_to(a[:, None, :], (E, T, Rn)).copy()
    ei, ti = st.index.get_level_values("ev").to_numpy(), st.index.get_level_values("t").to_numpy()
    va = np.zeros((E, T), bool)
    va[ei, ti] = True
    for c in ("s1", "s0", "xs", "xs0", "n", "news", "dsess"):
        a = np.full((E, T), np.nan)
        a[ei, ti] = st[c].to_numpy()
        last = np.take_along_axis(a, np.maximum.accumulate(np.where(va, np.arange(T), 0), axis=1), 1)  # padded steps repeat the last one: no-ops
        I[c] = np.where(va, a, 0.0 if c in ("n", "news", "dsess") else last)
    day, ist, vi = np.full((E, T), -1), np.zeros((E, T), bool), np.zeros((E, T), bool)
    day[ei, ti] = st["day"].map({d: i for i, d in enumerate(sorted(st["day"].unique()))}).to_numpy()
    ist[ei, ti] = (st["day"] >= TEST_START).to_numpy()
    vi[ei, ti] = viol.reindex(st.index, fill_value=False).to_numpy()
    I.update(day=day, inwin=va, istest=ist, viol=vi)
    return I, cov, dict(n_src=n_src, news_src=news_src, vol_src=str(pf), st=st, xc=xc)


def report_sample(label, I, both, mask, news, inference):
    """Fit one sample (mask: likelihood weights over steps) and profile CI; with inference the day-cluster bootstrap and the bootstrap LR test."""
    P = make_panel(I, both)
    wt = P["wt"] * mask(P)
    nz = P["news"][(wt > 0) & (P["news"] != 0)]
    news = news and len(nz) > 0
    f, grid, lls = fit_global(P, news, FINE, wt)
    lo, hi = profile_ci(f, grid, lls)
    kap, obs = expit(f["th"][0]), (wt > 0) & (P["k"] > 0)
    nmed = float(np.median(P["n"][obs]))
    used = [2, 3, 4, 5, 6] + ([1] if news else [])  # kappa = 1 is a legitimate boundary, so index 0 is not counted
    edge = sum(min(f["th"][i] - BOX[i][0], BOX[i][1] - f["th"][i]) < 1e-3 for i in used)
    bi = beta_inference(P, f, wt, float(nz.std())) if news else None
    ident = bool(bi) and not bi["flat"]
    boot, lrv = pd.DataFrame(), (np.nan, np.nan)
    if inference:
        ud = np.unique(P["day"][wt > 0])
        didx = np.searchsorted(ud, np.where(wt > 0, P["day"], ud[0]))
        cnt = np.random.default_rng(SEED).multinomial(len(ud), np.full(len(ud), 1 / len(ud)), size=BOOT)
        draws = [fit_global(P, news, COARSE, wt * cnt[b][didx])[0]["th"] for b in range(BOOT)]
        boot = pd.DataFrame([dict(sample=label, draw=b, kappa=expit(th[0]), beta=th[1], omega=np.exp(th[2]), psi=np.exp(th[3]), q=np.exp(th[4])) for b, th in enumerate(draws)])
        lrv = lr_pvalue(I, P, news, f, wt, np.random.default_rng(SEED))
    g = (lambda c: boot[c]) if inference else (lambda c: pd.Series([np.nan]))
    rows = [("kappa", kap, g("kappa"), lo, hi), ("beta", f["th"][1], g("beta"), bi["lo"] if bi else np.nan, bi["hi"] if bi else np.nan), ("omega", np.exp(f["th"][2]), g("omega"), np.nan, np.nan),
            ("psi", np.exp(f["th"][3]), g("psi"), np.nan, np.nan), ("q_log_vol_ratio_per_session", np.exp(f["th"][4]), g("q"), np.nan, np.nan),
            ("P0v_initial_variance", np.exp(f["th"][5]), pd.Series([np.nan]), np.nan, np.nan), ("P0mu_initial_variance", np.exp(f["th"][6]), pd.Series([np.nan]), np.nan, np.nan),
            ("closure_same_day", closure(kap, nmed), closure(g("kappa"), nmed), closure(lo, nmed), closure(hi, nmed)),
            ("half_life_trades", half_life(kap), g("kappa").map(half_life), half_life(hi), half_life(lo))]
    pr = [dict(sample=label, param=n, est=v, profile_lo=a, profile_hi=b, boot_se=np.std(bv, ddof=1) if inference else np.nan,
               boot_lo=np.percentile(bv, 2.5) if inference else np.nan, boot_hi=np.percentile(bv, 97.5) if inference else np.nan)
          for n, v, bv, a, b in rows if ident or n != "beta"]  # beta only when identified
    if ident:  # beta in mu units per 1 sd of news_t over its nonzero steps, and the test of beta = 0
        pr += [dict(sample=label, param="beta_mu_move_per_1sd_news", est=f["th"][1] * bi["sd"], profile_lo=bi["lo"] * bi["sd"], profile_hi=bi["hi"] * bi["sd"]),
               dict(sample=label, param="LR_beta_eq_0", est=bi["lr"]), dict(sample=label, param="LR_beta_eq_0_chi2_1_p", est=bi["p"]), dict(sample=label, param="news_sd_nonzero", est=bi["sd"])]
    elif bi:
        pr += [dict(sample=label, param="beta NOT IDENTIFIED (flat profile: the 95% interval reaches the box or LR < 1e-6)", est=np.nan),
               dict(sample=label, param="LR_beta_eq_0", est=bi["lr"]), dict(sample=label, param="news_sd_nonzero", est=bi["sd"])]
    pr += [dict(sample=label, param=n, est=v) for n, v in (("loglik", f["ll"]), ("LR_kappa_eq_1", max(0.0, 2 * (f["ll"] - lls[-1]))), ("LR_kappa_eq_1_bootstrap_p", lrv[1]),
                                                          ("median_n", nmed), ("steps_with_obs", int(obs.sum())), ("parameters_at_box_edge", int(edge)))]
    return pr, boot, dict(sample=label, **naive({**P, "wt": wt}))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", choices=["midnight", "close"], default="midnight", help="step 78g day definition")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--touch", action="store_true", help="barrier (touch) rungs only instead of close-above rungs")
    ap.add_argument("--trade", action="store_true", help="out-of-sample trading test on the test window (parameters fitted on the train window only)")
    ap.add_argument("--full-report", action="store_true", help="train / test / both_ends / no_violations samples, bootstraps and the kappa = 1 test")
    a = ap.parse_args()
    close = a.day == "close"
    res = A / ("results_close" if close else "results")
    res.mkdir(parents=True, exist_ok=True)
    if a.synthetic:
        t = validate(200, os.cpu_count() or 1)
        t.to_csv(res / "kalman_synthetic.csv", index=False)
        print(t.T.to_string(float_format=lambda v: f"{v:.4g}"))
        return
    I, cov, flags = build_inputs(close, a.touch)
    news = bool(np.any(I["news"] != 0))
    P = make_panel(I)
    if a.trade:
        th = fit_global(P, False, FINE, P["wt"] * ~P["istest"])[0]["th"]  # train window only, no news
        t = trade_test(P, flags["st"], th)
        t.to_csv(res / "kalman_trade.csv", index=False)
        print("train-fitted theta [logit_kappa, beta, log_omega, log_psi, log_q, log_P0v, log_P0mu] =", np.round(th, 4))
        print(t.to_string(index=False, float_format=lambda v: f"{v:.5g}"))
        return
    ok = P["s_ok"] & P["wt"].astype(bool)
    cov += [("steps with a fitted s (>= 2 rungs, decreasing)", int(ok.sum())), ("median sigma_polymarket / sigma_stock (fitted steps)", float(np.median((P["s_hat"] / P["s_stock"])[ok]))),
            ("steps with an observation", int((P["k"] > 0).sum())), ("steps with a strike-order violation (close rungs)", int(P["viol"].sum())),
            ("news_t nonzero steps", int((P["news"][P["wt"] > 0] != 0).sum())), ("news_t sd (nonzero)", float(P["news"][P["news"] != 0].std()) if (P["news"] != 0).any() else np.nan),
            ("news_t min", float(P["news"].min())), ("news_t max", float(P["news"].max())), ("psi start", P["psi0"]), ("q start", P["q0"]), ("P0v start", P["pv0"])]
    samples = [("full", False, lambda P: 1.0, news, a.full_report)]
    if a.full_report:
        samples += [("train", False, lambda P: ~P["istest"], False, True), ("test", False, lambda P: P["istest"], news, True),
                    ("both_ends", True, lambda P: 1.0, news, False), ("no_violations", False, lambda P: ~P["viol"], news, False)]
    pr, bt, nv = [], [], []
    for label, both, mask, nw, inf in samples:
        p, b, n = report_sample(label, I, both, mask, nw, inf)
        pr, bt, nv = pr + p, bt + [b], nv + [n]
    params, nvdf, covdf = pd.DataFrame(pr), pd.DataFrame(nv), pd.DataFrame(cov, columns=["stat", "value"])
    outs = [("params", params), ("naive", nvdf), ("coverage", covdf)] + ([("boot", pd.concat(bt))] if a.full_report else [])
    for name, d in outs:
        d.to_csv(res / f"kalman_{name}.csv", index=False)
    fmt = lambda d: d.to_string(index=False, float_format=lambda v: f"{v:.4g}")
    smoke = flags["n_src"].startswith("rung") or not news
    md = [f"# Ladder Kalman model: {'SMOKE TEST (fallback inputs)' if smoke else 'results'}", "", f"- n_t: {flags['n_src']}", f"- news_t: {flags['news_src']}",
          f"- stock prices for sigma: {flags['vol_src']}", f"- rungs: {'touch' if a.touch else 'close-above'}", "", "## Parameters", "", fmt(params), "",
          "## Naive regressions", "", fmt(nvdf), "", "## Coverage", "", fmt(covdf), ""]
    (res / "kalman_summary.md").write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
