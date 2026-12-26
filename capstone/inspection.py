"""Reproduce the textile inspection exercise with synthetic roll-level data."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

SEED = 2018
MISS_COST = 8.0
FALSE_ALARM_COST = 1.0


def generate_rolls():
    """Generate one record per roll, with 30 rolls from each of 60 successive lots."""
    rng = np.random.default_rng(SEED)
    lot = np.repeat(np.arange(60), 30)
    tension = rng.normal(0, 1, len(lot)) + 0.012 * lot
    vibration = rng.normal(0, 1, len(lot))
    # Shared random effects make rolls from the same lot dependent.
    lot_effect = rng.normal(0, 0.48, 60)[lot]
    log_odds = -2.35 + 1.15 * tension + 0.83 * vibration + lot_effect
    probability = 1.0 / (1.0 + np.exp(-log_odds))
    defect = rng.binomial(1, probability)
    return lot, np.column_stack((tension, vibration)), defect


def score(y_true, inspect):
    """Report binary errors under the exercise's decision-cost convention."""
    tn, fp, fn, tp = confusion_matrix(y_true, inspect, labels=[0, 1]).ravel()
    total = FALSE_ALARM_COST * fp + MISS_COST * fn
    return int(fp), int(fn), int(tp), total / (tn + fp + fn + tp)


def choose_threshold(y_validation, probabilities):
    # The candidate set is fixed before evaluating the last 12 lots.
    # Among equal-cost thresholds, prefer the larger one to inspect fewer rolls.
    candidates = np.arange(1, 100) / 100
    return min(candidates, key=lambda t: (score(y_validation, probabilities >= t)[3], -t))


def main():
    lot, x, y = generate_rolls()
    train, validation, test = lot < 36, (lot >= 36) & (lot < 48), lot >= 48
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(x[train], y[train])
    valid_prob = model.predict_proba(x[validation])[:, 1]
    threshold = choose_threshold(y[validation], valid_prob)
    test_prob = model.predict_proba(x[test])[:, 1]
    bayes_threshold = FALSE_ALARM_COST / (FALSE_ALARM_COST + MISS_COST)

    print("Textile inspection | artificial roll-level data | seed", SEED)
    for name, mask in (("train", train), ("validation", validation), ("test", test)):
        print(f"{name:10s} {mask.sum():4d} rolls  {y[mask].sum():3d} defective")
    print(f"Threshold chosen on validation: {threshold:.2f}")
    print(f"Cost-rule threshold for a calibrated probability: {bayes_threshold:.3f}")
    print(f"{'Test policy':24s} {'inspected':>9s} {'FP':>4s} {'FN':>4s} {'TP':>4s} {'loss/roll':>10s}")
    decisions = {
        "Inspect none": np.zeros(test.sum(), dtype=bool),
        "Inspect all": np.ones(test.sum(), dtype=bool),
        "Threshold 0.50": test_prob >= 0.5,
        "Cost-rule threshold": test_prob >= bayes_threshold,
        "Validation threshold": test_prob >= threshold,
    }
    for label, decision in decisions.items():
        fp, fn, tp, loss = score(y[test], decision)
        print(f"{label:24s} {decision.sum():9d} {fp:4d} {fn:4d} {tp:4d} {loss:10.3f}")


if __name__ == "__main__":
    main()
