"""Tests of scripts/analysis/19_ladder_kalman.py: small unit checks by default, the simulation validation table on request.

    uv run pytest tests/test_ladder_kalman.py                  (seconds)
    RUN_SLOW=1 uv run pytest tests/test_ladder_kalman.py -s    (size / power / bias tables on simulated panels: compute-heavy, run on the HPC)
"""
from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from scipy.stats import norm

spec = importlib.util.spec_from_file_location("ladder_kalman_19", Path(__file__).resolve().parents[1] / "scripts/analysis/19_ladder_kalman.py")
lk = importlib.util.module_from_spec(spec)
sys.modules["ladder_kalman_19"] = lk  # forked workers pickle the simulation functions by module name
spec.loader.exec_module(lk)


def _ladder(mu=0.3, s=0.1):
    """Noise-free ladder with x* = 0: two close rungs, an up and a down barrier, all priced from one mu."""
    lnK = np.array([[[mu - s, mu + s, mu + 0.5 * s, mu - 0.5 * s]]])
    P = np.array([[[norm.cdf(1.0), norm.cdf(-1.0), 2 * norm.cdf(-0.5), 2 * norm.cdf(-0.5)]]])
    z = np.zeros((1, 1))
    return dict(lnK=lnK, P1=P, P0=np.full_like(P, np.nan), fresh0=np.zeros(P.shape, bool), touch=np.array([[[False, False, True, True]]]),
                sgn=np.array([[[1.0, 1.0, -1.0, 1.0]]]), s1=z + s, s0=z + s, xs=z, xs0=z, n=z + 1, news=z, dsess=z + 1, day=z.astype(int), inwin=np.ones((1, 1), bool))


def test_extreme_price_rungs_do_not_break_the_first_step():
    """Rungs at p = 0.006 to 0.011 far from x* (the case where a diffuse Gauss-Newton start diverged): finite likelihood, mu stays near x*."""
    I = _ladder()
    I["P1"] = np.array([[[0.011, 0.01, 0.007, 0.006]]])
    P = lk.make_panel(I)
    tr = {}
    ll = lk.loglik(np.array([0.0, 0.0, np.log(0.004), np.log(0.05), np.log(0.01), np.log(0.01), np.log(0.01)]), P, trace=tr)
    assert np.isfinite(ll) and abs(tr["mu"][0][0]) < 5 * np.sqrt(0.01 + 0.0)


def test_two_d_filter_runs_and_likelihood_prefers_the_true_q():
    """A random-walk scale (q = 0.05) must beat q -> 0 and a wildly large q at the true theta (80 events, small noise)."""
    rng = np.random.default_rng(1)
    I = lk.simulate(rng, E=80, kappa=0.5, psi=0.02, q=0.05, pv=0.01)
    P = lk.make_panel(I)
    th = np.array([0.0, 0.0, np.log(0.004), np.log(0.02), np.log(0.05), np.log(0.01), np.log(1e-4)])
    ll = lambda lq: lk.loglik(np.r_[th[:4], lq, th[5:]], P)
    assert np.isfinite(ll(th[4])) and ll(th[4]) > ll(np.log(1e-6)) and ll(th[4]) > ll(np.log(5.0))


def test_trade_counts(tmp_path, monkeypatch):
    """n_t counts trades on an event's conditions in [start, end) of each step."""
    d = tmp_path / "data/polymarket/trades/contract_type=close_ladder/year=2026/month=9"
    d.mkdir(parents=True)
    pd.DataFrame({"market_id": ["c1"] * 4, "ts_s": [10, 20, 30, 100]}).to_parquet(d / "part-0.parquet")
    pd.DataFrame({"market_id": ["c2"] * 2, "ts_s": [25, 35]}).to_parquet(d / "part-1.parquet")
    monkeypatch.chdir(tmp_path)
    idx = pd.MultiIndex.from_tuples([(0, 0), (0, 1)], names=["ev", "t"])
    bnd = pd.DataFrame({"start": [0, 30], "end": [30, 200]}, index=idx)
    assert lk.trade_counts(pd.Series({"c1": 0, "c2": 0}), bnd, idx).tolist() == [3.0, 3.0]


@pytest.mark.skipif(not os.environ.get("RUN_SLOW"), reason="compute-heavy: simulation validation table")
def test_validation_table():
    t = lk.validate(100, workers=min(8, os.cpu_count() or 1)).set_index("scenario")
    print("\n" + t.T.to_string(float_format=lambda v: f"{v:.4g}"))
    assert t.loc["efficient", "reject_kappa1_pb"] <= 0.15  # nominal 5%
    assert t.loc["beta0.0", "reject_beta0"] <= 0.12 and t.loc["beta1.0", "reject_beta0"] > t.loc["beta0.0", "reject_beta0"]
