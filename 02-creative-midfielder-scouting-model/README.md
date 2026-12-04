# 02 · Explainable scouting model for creative midfielders

**Question:** Which midfielders in Europe's top five leagues (2017/18) create at a level that could
complement Pascal Groß at Brighton, and can the ranking be explained to a coach?

**Notebook:** [`creative_midfielder_scouting_model.ipynb`](creative_midfielder_scouting_model.ipynb) ·
**Reports:** [technical](reports/Technical_Report.pdf), [non-technical](reports/Non_Technical_Report.pdf) ·
**Output:** [`outputs/midfielder_rankings.csv`](outputs/midfielder_rankings.csv) (all 726 midfielders)

## Pipeline
```
3.2M raw Wyscout events (5 leagues)
  → per-match KPIs → minutes-weighted season per-90 rates (2,618 players)
  → midfielders with ≥ 900 min (726)
  → z-scores within each league (removes league-style bias)
  → CCI (Creative Contribution Index) and BSI (Ball Security Index)
  → Ridge regression: KPIs + indices → xG + xA per 90, 5-fold CV
  → Random Forest comparison (robustness check)
  → final score = 0.6·model + 0.3·CCI + 0.1·BSI (each min-max scaled)
```

**CCI** = 0.30·z(key passes) + 0.20·z(final-third passes) + 0.20·z(deep progressions)
+ 0.15·z(switches) + 0.15·z(attacking-third touches)

## Results
- **Cross-validated performance:** MAE 0.127 ± 0.005, R² 0.60 ± 0.05 (n = 726).
- **Sanity check:** Özil, David Silva and De Bruyne rank 1–3.
- **Realistic targets:** Jonathan Viera (Las Palmas) ranks 4th, with a CCI close to De Bruyne's.
  Luis Alberto (Lazio) ranks 16th.
- **Stability:** the top 25 is unchanged when the minutes filter moves to 600 or 1200.
- **Interpretation:** the coefficients show touches in the attacking third as the strongest
  driver. Final-third passes and crosses turn negative once touches are controlled for, so volume
  without penetration is not rewarded.

<img src="figures/cci_vs_model.png" width="55%"> <img src="figures/ridge_coefficients.png" width="43%">

## Ridge vs Random Forest
Both models were compared on the same folds, using out-of-fold predictions only.

| Features | Model | MAE | R² |
|---|---|---|---|
| Full | Ridge | 0.127 | 0.60 |
| Full | Random Forest | 0.138 | 0.54 |
| Without key passes / CCI | Ridge | 0.133 | 0.57 |
| Without key passes / CCI | Random Forest | 0.140 | 0.53 |

- Ridge wins: the partial-dependence curves are close to linear, so the forest's flexibility does
  not help with 726 players.
- Permutation importance (forest) and coefficients (Ridge) agree that attacking-third touches
  matter most, followed by key passes.
- Dropping the key-pass features costs Ridge only ~0.03 R², so the xA proxy overlap is small.
- The shortlist barely moves between models: ρ = 0.97 between final scores, and 21 of the top 25
  are the same.

<img src="figures/rf_vs_ridge_importance.png" width="100%">

## Limitations (also in the notebook)
- xA is a proxy (0.08 × key passes), and key passes are also a feature. The check above shows
  that this inflates R² only slightly (≈ 0.03).
- Minutes: every player with an event in a match is credited with 90 minutes.
- xG is a distance-only logistic proxy; the open dataset has no shot xG.
- The KPIs count open-play *Pass* events only. Groß's set-piece deliveries (29 of his 41 tagged key
  passes) are not captured, which is why he ranks mid-table.

## Note on the reports
The technical report also describes an expected-threat (xT) layer with a pressure-resilience bonus
(PRV), run from a separate script that is not part of this repository. The notebook contains
the CCI/BSI/Ridge pipeline only.
