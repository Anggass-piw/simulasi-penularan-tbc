"""Analisis sensitivitas global dengan Latin Hypercube Sampling (LHS)."""
import numpy as np
import pandas as pd
from scipy.stats import qmc, spearmanr
from seil_model import load_params, simulate, incidence_per_100k

BOUNDS = {"beta": (5.0, 14.0), "tau": (0.4, 1.6), "cure": (0.6, 0.97), "reengage": (0.1, 0.8)}


def run_lhs(n_samples=64, years=5, seed=42):
    base = load_params()
    sampler = qmc.LatinHypercube(d=len(BOUNDS), seed=seed)
    unit = sampler.random(n_samples)
    l_bounds = [BOUNDS[k][0] for k in BOUNDS]; u_bounds = [BOUNDS[k][1] for k in BOUNDS]
    samples = qmc.scale(unit, l_bounds, u_bounds)
    rows = []
    for s in samples:
        params = {**base, **dict(zip(BOUNDS, s))}
        _, y, p = simulate(years, params)
        rows.append({**dict(zip(BOUNDS, np.round(s, 3))), "incidence_5yr": round(float(incidence_per_100k(y, p)[-1]), 2)})
    df = pd.DataFrame(rows)
    corr = {k: round(float(spearmanr(df[k], df["incidence_5yr"]).statistic), 3) for k in BOUNDS}
    return df, corr


if __name__ == "__main__":
    df, corr = run_lhs()
    print("korelasi Spearman terhadap insidens 5 tahun:", corr)
    print("rentang insidens:", round(df["incidence_5yr"].min(), 1), "-", round(df["incidence_5yr"].max(), 1), "per 100k")
