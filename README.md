# EE631 Soft Robotics Course Project: Dijkstra vs A* on Shape-Space Graphs

Luke Buckley | Student ID 22504436 | **Case 2**: start shape 813, goal shape 331, box centre (-20, 2, 59) mm, lambda = 1.0

Paper: C. Veil, M. Flaschel, E. Kuhl, *Shape-Space Graphs: Fast and Collision-Free Path Planning for Soft Robots*, arXiv:2510.03547v2.
Author code and toy data: https://github.com/cayobro/shape-space-graphs (commit `2901f5f`).

## Files

| File | What it is |
|---|---|
| `22504436.ipynb` | The module's lab notebook with my student ID in Cell 2 and **my A\* search in Cell 6** |
| `EE631_Baseline_Lab.zip` | The supplied lab bundle: unchanged author code, toy data and the helper `lab_support.py` |
| `22504436_results.zip` | Results downloaded from my Colab run (CSV tables, routes, settings, figures) |
| `results/` | The same CSV, JSON and PNG files unzipped, for viewing here |
| `extra/input_effects.py` | Small extra script for Fig. 3 of the report (effect of each input) |

## How to repeat the run

1. Open `22504436.ipynb` in Google Colab (CPU runtime).
2. Choose **Runtime > Run all**.
3. When the first cell asks, upload `EE631_Baseline_Lab.zip` (keep it zipped).
4. The notebook runs the original example, my case with Dijkstra, and then Dijkstra against my A*.
5. The last cell downloads the results ZIP.

No other set-up is needed. The only load fix is the data path, which the helper passes at run time. No author file is edited.

## What is my own code

Only the `astar` function in Cell 6. The graph, collision checks, penalty, Dijkstra, timing and plots come from the supplied helper `lab_support.py`.

## Settings

- Original run: Dijkstra, k = 20, weights (1, 1, 1), box centre (-20, 0, 60) mm, half-sizes (15, 10, 15) mm, zero margin, 3 intermediate shapes.
- Case 2: same k, weights and box size; box centre (-20, 2, 59) mm; arm radius 4.5 mm; 21 shapes checked per connection; a connection is rejected if its smallest checked gap is 0 or less.
- Penalty: lambda * (1 - c / 5 mm)^2 when 0 < c < 5 mm, otherwise 0. Tested lambda = 0, 1, 2.
- A* estimate (weight 1): h(n) = RMS shape distance to the goal + length of the input difference to the goal.

## Results (from `results/case_2_comparison_metrics.csv`)

| Method | lambda | Route cost | Explored nodes | Tip travel (mm) | Smallest checked gap (mm) | Median search (ms) |
|---|---|---|---|---|---|---|
| Dijkstra | 0 | 13.325 | 448 | 126.70 | 4.355 | 4.22 |
| A* | 0 | 13.325 | 394 | 126.70 | 4.355 | 16.90 |
| Dijkstra | 1 | 13.358 | 427 | 126.70 | 4.355 | 4.22 |
| A* | 1 | 13.358 | 377 | 126.70 | 4.355 | 17.16 |
| Dijkstra | 2 | 13.392 | 418 | 126.70 | 4.355 | 3.85 |
| A* | 2 | 13.392 | 374 | 126.70 | 4.355 | 15.06 |

All six routes use the same shapes: 813, 893, 196, 510, 306, 187, 789, 677, 331.
Search times depend on the Colab machine. Costs, routes and explored nodes do not.

## Credits

Author code and data: Veil, Flaschel and Kuhl. Notebook and helper: EE631, Dept. of Electronic Engineering, Maynooth University.
