# 04 · Off-ball runs in the 2023 Champions League final: Bernardo Silva

**Question:** How did Bernardo Silva move without the ball in the final third against Inter, and how
does that compare with Inter's left wing-back Federico Dimarco?

**Notebook:** [`offball_runs_ucl_final.ipynb`](offball_runs_ucl_final.ipynb) · **Written analysis:** [`report/Bernardo_Silva_Offball_Runs.pdf`](report/Bernardo_Silva_Offball_Runs.pdf)

## Method
- Respovision tracking-derived runs for Man City 1–0 Inter. Only runs that end in the final third
  are kept.
- Run direction is summarised with **circular statistics**: mean angle, circular σ and resultant
  length R. An arithmetic mean of angles is wrong when they wrap around 0°/360°.
- **K-means** (k = 3) on unit direction vectors and start positions identifies typical run shapes.

## Findings
| | Runs | Mean direction | Circular σ | R | Forward share |
|---|---|---|---|---|---|
| Bernardo Silva | 21 | 53° (forward and inside) | 81° | 0.37 | 71 % |
| Federico Dimarco | 13 | 338° (forward and slightly inside, mirrored) | 57° | 0.61 | 77 % |

Bernardo started mostly on the right and bent his runs inside towards the half-space, staying short
of the box. The direction varied a lot from run to run (low R), which points to reactive movement
rather than a fixed pattern. Dimarco's runs were more vertical and more consistent.

<img src="figures/run_maps.png" width="100%">

## Correction to the original analysis
The run coordinates are already normalised so that each team attacks towards x = 100 in both halves
(runs flagged *into box* end at x ≈ 84–99 for both teams in both periods). The first version of
this analysis flipped second-half coordinates, which mirrored eight second-half runs from City's
own third into the final third. The written analysis (PDF) uses those earlier numbers (18 runs,
mean 56°, σ 63°, R 0.55). The notebook uses the corrected data (21 runs, mean 53°, σ 81°, R 0.37).
The tactical reading of forward-and-inside runs from the right still holds.
