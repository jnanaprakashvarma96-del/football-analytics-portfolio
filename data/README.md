# Data

Nothing in this folder is committed. Run `bash scripts/download_data.sh` from the repo root to populate it:

```
data/
├── wyscout/        events_<competition>.json, matches_<competition>.json, players.json, teams.json
└── respovision/    18768058_runs.parquet (+ events, stories, tracks)
```

| Dataset | Used in | Licence / source |
|---|---|---|
| Wyscout soccer match event dataset, 2017/18 top-5 leagues | 01, 02 | Pappalardo et al. (2019), *A public data set of spatio-temporal match events in soccer competitions*, Scientific Data 6, 236. CC BY 4.0. Mirror: github.com/koenvo/wyscout-soccer-match-event-dataset |
| Respovision tracking-derived runs, UCL final 2023 (Man City v Inter) | 04 | Course material published by Twelve Football: github.com/twelvefootball/twelve-respovision-CL-final |
| StatsBomb open data, Euro 2024 | 03 | Loaded through `mplsoccer.Sbopen`; github.com/statsbomb/open-data |
