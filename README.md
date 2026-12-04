# Football Analytics Portfolio

Four analytics projects built on public football event and tracking data, written during the
*Mathematical Modelling in Football* module of my MSc in Industrial Analytics at Uppsala University.
Each project starts from a recruitment or tactical question and works through raw data to a
decision a coach or scout could act on.

**Kammila Jnana Prakash**

| # | Project | Question | Methods | Data |
|---|---|---|---|---|
| 01 | [Brighton attack profile](01-brighton-attack-profile) | Where did Brighton's chances come from in 2017/18, and what profile should they recruit? | Event-sequence feature engineering, per-90 normalisation, spatial density and zone analysis, benchmarking | Wyscout, Premier League 2017/18 (643k events) |
| 02 | [Creative midfielder scouting model](02-creative-midfielder-scouting-model) | Which midfielders in Europe's top five leagues could add a second creative outlet? | KPI extraction from 3.2M events, league-wise z-scores, composite indices, Ridge regression vs Random Forest (5-fold CV, permutation importance, partial dependence) | Wyscout, top-5 leagues 2017/18 |
| 03 | [Defensive midfielder profiling](03-defensive-midfielder-profiling-euro2024) | How do three holding midfielders differ in how they defend and progress? | Custom metrics (zone weighting, possession-chain analysis), pitch maps | StatsBomb open data, Euro 2024 |
| 04 | [Off-ball runs, UCL final 2023](04-offball-runs-ucl-final-2023) | How did Bernardo Silva move without the ball in the final third? | Circular statistics, k-means clustering of run vectors | Respovision tracking-derived runs |

<p align="center">
  <img src="02-creative-midfielder-scouting-model/figures/cci_vs_model.png" width="48%">
  <img src="04-offball-runs-ucl-final-2023/figures/run_maps.png" width="48%">
</p>

## Repository layout

```
├── 01-brighton-attack-profile/              notebook, figures, scouting report (PDF)
├── 02-creative-midfielder-scouting-model/   notebook, figures, rankings CSV, technical + non-technical reports
├── 03-defensive-midfielder-profiling-euro2024/
├── 04-offball-runs-ucl-final-2023/          notebook, figures, written analysis (PDF)
├── common/                                  shared Wyscout loaders and pitch drawing
├── scripts/download_data.sh                 fetches the open datasets into data/
└── requirements.txt
```

## Running the notebooks

```bash
git clone <this-repo>
cd football-analytics-portfolio
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
bash scripts/download_data.sh      # ~1 GB unzipped Wyscout + Respovision files into data/
jupyter lab
```

Every notebook is saved with its outputs, so it can be read on GitHub without running anything.
Project 03 downloads StatsBomb data on the fly and needs no setup. Projects 01 and 02 each run in
under a minute on a laptop with 8 GB RAM.

## Data and credits

- **Wyscout:** Pappalardo, L., Cintia, P., Rossi, A. et al. *A public data set of spatio-temporal
  match events in soccer competitions.* Scientific Data 6, 236 (2019). CC BY 4.0.
- **StatsBomb** open data, accessed through [mplsoccer](https://mplsoccer.readthedocs.io).
- **Respovision** tracking-derived run data for the 2023 UCL final, published by Twelve Football
  as course material.

No data is stored in this repository; see [data/README.md](data/README.md).
