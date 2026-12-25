# simulasi-penularan-tbc

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Kesehatan-10B981?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Simulasi penularan tuberkulosis dengan model SEIL, skenario intervensi (penemuan kasus, kepatuhan), analisis sensitivitas Latin Hypercube, dan dashboard Plotly.

![Preview simulasi-penularan-tbc](assets/preview.png)

## Struktur Proyek

```
simulasi-penularan-tbc/
├── .gitignore
├── requirements.txt
├── configs/
│   ├── epi_params.yaml
├── src/
│   ├── dashboard.py
│   ├── intervention_scenarios.py
│   ├── seil_model.py
│   ├── sensitivity_lhs.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/intervention_scenarios.py
python src/sensitivity_lhs.py
python src/dashboard.py
```

Parameter di `configs/epi_params.yaml`; dashboard di `dashboard_tbc.html`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
