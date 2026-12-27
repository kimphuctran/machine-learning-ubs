"""Audit two textile inspection policies on the same simulated production lots."""

import argparse
from math import log, sqrt
from pathlib import Path
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Support the same "python labs/..." entry point as the other practicals.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from capstone.inspection import (
    FALSE_ALARM_COST, MISS_COST, choose_threshold, generate_rolls, score,
)

FLIP_LIMIT = 0.15
DELTA = 0.05


def audit(authorized=False):
    lots, inputs, labels = generate_rolls()
    fit = lots < 36
    validation = (lots >= 36) & (lots < 48)
    audit_rows = lots >= 48

    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(inputs[fit], labels[fit])
    valid_scores = model.predict_proba(inputs[validation])[:, 1]
    incumbent_threshold = choose_threshold(labels[validation], valid_scores)
    candidate_threshold = FALSE_ALARM_COST / (FALSE_ALARM_COST + MISS_COST)

    # Freeze both policies before using labels from the final 12 lots.
    probability = model.predict_proba(inputs[audit_rows])[:, 1]
    incumbent = probability >= incumbent_threshold
    candidate = probability >= candidate_threshold
    lot = lots[audit_rows]
    y = labels[audit_rows]
    incumbent_correct = incumbent == y
    candidate_correct = candidate == y
    lost = incumbent_correct & ~candidate_correct
    gained = ~incumbent_correct & candidate_correct

    print(f"Chronological replay: incumbent {incumbent_threshold:.2f}, "
          f"candidate {candidate_threshold:.3f}.")
    print("Lot  rolls  lost correct  gained correct  incumbent cost  candidate cost")
    lot_rates = []
    for lot_id in np.unique(lot):
        rows = lot == lot_id
        lot_rates.append(lost[rows].mean())
        old_cost = score(y[rows], incumbent[rows])[3]
        new_cost = score(y[rows], candidate[rows])[3]
        print(f"{lot_id:3d}  {rows.sum():5d}  {lost[rows].sum():12d}  "
              f"{gained[rows].sum():14d}  {old_cost:14.3f}  {new_cost:14.3f}")

    old_cost = score(y, incumbent)[3]
    new_cost = score(y, candidate)[3]
    joint_rate = lost.mean()
    # Every lot has 30 rolls. With unequal lot sizes the two estimands differ.
    lot_mean = np.mean(lot_rates)
    radius = sqrt(log(1 / DELTA) / (2 * len(lot_rates)))
    upper = min(1.0, lot_mean + radius)
    print(f"Rolls: {len(y)}. Disagreements: {np.count_nonzero(candidate != incumbent)}.")
    print(f"Correct decisions lost: {lost.sum()}/{len(y)} = {joint_rate:.3f} of all rolls; "
          f"{lost.sum()}/{incumbent_correct.sum()} = {lost[incumbent_correct].mean():.3f} "
          "among incumbent-correct rolls.")
    print(f"Corrections: {gained.sum()}/{len(y)}. Mean cost per roll: "
          f"{old_cost:.3f} to {new_cost:.3f}.")
    print(f"Equal-lot mean harm {lot_mean:.3f}; one-sided 95% independent-lot "
          f"Hoeffding upper bound {upper:.3f}; declared limit {FLIP_LIMIT:.3f}.")

    reasons = []
    if new_cost >= old_cost:
        reasons.append("candidate has no measured cost improvement")
    if upper > FLIP_LIMIT:
        reasons.append("upper harm bound exceeds limit")
    if not authorized:
        reasons.append("reviewer has not authorized the teaching scenario")
    decision = "HOLD: " + "; ".join(reasons) if reasons else "ELIGIBLE AND AUTHORIZED"
    print(decision)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--authorize", action="store_true",
                        help="simulate reviewer authorization for this exercise")
    audit(parser.parse_args().authorize)
