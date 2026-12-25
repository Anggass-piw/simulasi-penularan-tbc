"""Model SEIL penularan tuberkulosis: S (rentan), E (laten), I (infeksius), L (putus pengobatan)."""
from pathlib import Path
import numpy as np
import yaml
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {"beta": 9.0, "sigma": 0.12, "tau": 0.9, "cure": 0.85, "reengage": 0.4,
            "mu_tb": 0.18, "rho": 0.3, "population": 270e6}


def load_params(path=ROOT / "configs/epi_params.yaml"):
    cfg = yaml.safe_load(Path(path).read_text())
    return {**DEFAULTS, **cfg}


def rhs(t, y, p):
    S, E, I, L = y
    N = S + E + I + L
    force = p["beta"] * S * (I + p["rho"] * L) / max(N, 1e-12)
    dS = -force
    dE = force - p["sigma"] * E
    dI = p["sigma"] * E - p["tau"] * I - p["mu_tb"] * I
    dL = (1 - p["cure"]) * p["tau"] * I - p["reengage"] * L - p["mu_tb"] * L
    return [dS, dE, dI, dL]


def simulate(years=10, params=None, y0=None, t_eval=None):
    p = {**DEFAULTS, **(params or {})}
    N = p["population"]
    if y0 is None:
        y0 = np.array([0.72, 0.24, 0.03, 0.01]) * N
    if t_eval is None:
        t_eval = np.arange(0, years * 12 + 1, dtype=float)
    sol = solve_ivp(rhs, (0, years * 12), y0, args=(p,), t_eval=t_eval, method="RK45", rtol=1e-6)
    return sol.t / 12.0, sol.y, p


def incidence_per_100k(y, p):
    return p["sigma"] * y[1] / p["population"] * 1e5


if __name__ == "__main__":
    t, y, p = simulate(10)
    print("insidens tahun ke-10 (per 100k):", round(float(incidence_per_100k(y, p)[-1]), 1))
