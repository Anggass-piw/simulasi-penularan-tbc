"""Skenario intervensi TB: penemuan kasus, kepatuhan pengobatan, dan kombinasi."""
from seil_model import load_params, simulate, incidence_per_100k, DEFAULTS


def build_scenarios(base=None):
    p = {**DEFAULTS, **(base or load_params())}
    return {
        "Baseline": {},
        "Penemuan kasus +40%": {"tau": p["tau"] * 1.4},
        "Kepatuhan pengobatan": {"cure": 0.95, "reengage": 0.7},
        "Kombinasi": {"tau": p["tau"] * 1.4, "cure": 0.95, "reengage": 0.7},
    }


def run_scenarios(years=10):
    base = load_params()
    results = {}
    for name, change in build_scenarios(base).items():
        t, y, p = simulate(years, {**base, **change})
        results[name] = {"t": t, "incidence": incidence_per_100k(y, p), "states": y, "params": p}
    return results


if __name__ == "__main__":
    for name, r in run_scenarios().items():
        print(f"{name:24s}: insidens awal {r['incidence'][0]:.1f} -> akhir {r['incidence'][-1]:.1f} per 100k")
