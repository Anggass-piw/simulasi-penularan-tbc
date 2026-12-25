"""Dashboard Plotly simulasi TB: skenario intervensi dan sensitivitas parameter."""
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from intervention_scenarios import run_scenarios
from sensitivity_lhs import run_lhs

ROOT = Path(__file__).resolve().parents[1]


def build_dashboard(out=ROOT / "dashboard_tbc.html"):
    scen = run_scenarios(10)
    lhs, corr = run_lhs(48, 5)
    fig = make_subplots(rows=1, cols=2, subplot_titles=("Insidens TB per 100.000 penduduk", "Korelasi sensitivitas (Spearman)"),
                        column_widths=[0.62, 0.38])
    for name, r in scen.items():
        fig.add_trace(go.Scatter(x=r["t"], y=r["incidence"], name=name, mode="lines"), row=1, col=1)
    items = sorted(corr.items(), key=lambda kv: abs(kv[1]))
    fig.add_trace(go.Bar(x=[v for _, v in items], y=[k for k, _ in items], orientation="h",
                         marker_color=["#c62828" if v > 0 else "#1565c0" for _, v in items], showlegend=False), row=1, col=2)
    fig.update_xaxes(title_text="Tahun", row=1, col=1)
    fig.update_xaxes(title_text="Korelasi dengan insidens", range=[-1, 1], row=1, col=2)
    fig.update_layout(title="Simulasi Penularan TB - Skenario Intervensi & Sensitivitas Global", height=520, template="plotly_white")
    fig.write_html(out, include_plotlyjs="cdn")
    return out


if __name__ == "__main__":
    print("dashboard:", build_dashboard())
