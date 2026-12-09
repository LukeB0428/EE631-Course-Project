"""
input_effects.py - small extra check for Section II-B and Fig. 3 of my report.

For each of the three inputs it finds the stored shape that is closest to
"this input = -1.5, the other two = 0", prints its ID, inputs and centreline length,
and draws the three shapes with the straight arm.

Usage (after unzipping EE631_Baseline_Lab.zip next to this folder):
    python extra/input_effects.py
    python extra/input_effects.py path/to/toy-data
"""
import pickle
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

data = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("ee631_baseline/author/toy-data")
r = pickle.load(open(data / "shapes.pickle", "rb"))            # (1001, 100, 3) centrelines in metres
gamma = pickle.load(open(data / "activations.pickle", "rb"))   # (1001, 3) fibre inputs


def length_mm(shape):
    """Centreline length: add up the distances between neighbouring points."""
    return 1000 * np.linalg.norm(np.diff(shape, axis=0), axis=1).sum()


straight = int(np.argmin(np.linalg.norm(gamma, axis=1)))       # the shape with inputs (0, 0, 0)
chosen = [straight]
for k in range(3):
    target = np.zeros(3)
    target[k] = -1.5
    chosen.append(int(np.argmin(np.linalg.norm(gamma - target, axis=1))))

ax = plt.figure(figsize=(6, 5)).add_subplot(projection="3d")
for i in chosen:
    g = gamma[i]
    print(f"shape {i}: gamma = ({g[0]:.2f}, {g[1]:.2f}, {g[2]:.2f}), length = {length_mm(r[i]):.1f} mm")
    ax.plot(*(r[i] * 1000).T, label=f"shape {i}: gamma = ({g[0]:.2f}, {g[1]:.2f}, {g[2]:.2f})")
ax.set(xlabel="x (mm)", ylabel="y (mm)", zlabel="z (mm)", title="Effect of each input")
ax.legend(fontsize=7)
plt.savefig("input_effects.png", dpi=200, bbox_inches="tight")
print("Saved input_effects.png")
