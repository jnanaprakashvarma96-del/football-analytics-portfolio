# 03 · Defensive midfielder profiling: Palhinha, Fabián Ruiz and Kanté at Euro 2024

**Question:** "Defensive midfielder" covers very different jobs. Can a few transparent event-data
metrics separate them?

**Notebook:** [`defensive_midfielder_profiling.ipynb`](defensive_midfielder_profiling.ipynb) · Data: StatsBomb open data via `mplsoccer` (no download needed)

## Metrics
| Metric | Definition |
|---|---|
| ZDA/90 | Zone-weighted defensive actions (duels, interceptions, recoveries), weighted towards the central screening zone |
| SCR/90 | Interceptions in front of the own box |
| CDR | Clean-defending rate: (won tackles + successful interceptions) / (tackles + interceptions + fouls + dribbled past) |
| TK% | Share of opponent counter-attacks in which the player made a defensive action |
| PSI/90 | Progressive passes − 0.8 × (miscontrols + dispossessions), per 90 |
| W→F3% | Share of ball wins whose possession reaches the final third |

Minutes are calculated from starting line-ups and substitution events, including extra time.

## Findings
- **Palhinha, the destroyer:** by far the highest defensive volume and the only one who regularly
  stopped counters, but the least clean and the least likely to turn wins into attacks.
- **Fabián Ruiz, the controller and launcher:** the lowest defensive volume, but the most
  progressive passer and the best at turning wins into final-third attacks.
- **Kanté, the clean anticipator:** the highest clean-defending rate and the most screening
  interceptions, but the lowest progression.

<img src="figures/role_and_impact_maps.png" width="100%">
<img src="figures/defensive_action_maps.png" width="100%">

**Caveat:** tournament samples of 4–6 matches per player.
