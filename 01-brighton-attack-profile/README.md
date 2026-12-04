# 01 · Brighton & Hove Albion 2017/18: attack profile

**Question:** Where did Brighton's chances come from in their first Premier League season, and which
player profiles would make the attack less predictable?

**Notebook:** [`brighton_attack_profile.ipynb`](brighton_attack_profile.ipynb) · **Report:** [`report/Brighton_Attack_Analysis.pdf`](report/Brighton_Attack_Analysis.pdf)

## What the notebook does
1. Flattens 643k Premier League events into a time-ordered table and flags creative actions:
   progressive passes, passes into the box, key passes and assists (next-event logic), crosses and
   smart passes.
2. Computes per-90 rates using exact minutes from line-ups and substitutions.
3. Measures how concentrated creation was, and maps progression and box entries by channel and sector.
4. Runs the same KPI pipeline on reference creative midfielders (De Bruyne, Silva, Eriksen,
   Loftus-Cheek, Forsberg) for a like-for-like benchmark.

## Key findings
- **One creative hub:** Pascal Groß was involved in ~22 % of Brighton's key passes, ~18 % of passes
  into the box and ~25 % of crosses.
- **Wide and cross-heavy:** ~85 % of passes into the box started in the wide channels. Only ~15 %
  started centrally.
- **Groß covered both half-spaces:** his progressive passes start from the left and right
  half-spaces in roughly equal measure, while Knockaert worked from the right wing only.
- **Gap to the elite:** Groß's open-play smart passes per 90 (1.2) were well under a third of
  De Bruyne's or Silva's (≈ 4).

→ Recruitment need: a central playmaker and a second creator, the target of project 02.

<img src="figures/box_entry_sectors.png" width="45%"> <img src="figures/progression_and_box_density.png" width="53%">

## Notes
- The original analysis used hard-coded "approximate" benchmark values for Maddison and Grealish.
  Both played in the Championship in 2017/18, which is not in the dataset, so they were replaced
  by benchmarks computed from the data with the same pipeline.
- The PDF report was written from an earlier version of the analysis. Where the two differ (for
  example the share of central box entries), the notebook numbers are the reproducible ones.
