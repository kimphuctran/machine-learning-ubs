# Capstone. Which rolls should be inspected?

A weaving line measures tension and vibration on each finished roll. Before dispatch, a technician may inspect a roll for a defect. The class will build a decision rule and defend its use under a stated cost. All observations in this exercise are simulated. The labels represent a later reference examination available for every roll in the experiment.

## Operational question

The decision unit is one roll. Both sensors are available before inspection. The positive class is a defective roll. A false alarm costs one unit and a missed defect costs eight. Correct decisions have zero incremental cost in this exercise. For $n$ rolls the empirical loss is

$$
L=\frac{\mathrm{FP}+8\,\mathrm{FN}}{n}.
$$

A probability estimate $p$ gives expected loss $1-p$ for inspecting and $8p$ for passing. Thus a calibrated model calls for inspection when $p\ge 1/9$. This threshold depends on the specified *incremental* costs. A fixed inspection charge for every inspected roll would change the comparison.

## Data and split

The script generates 60 successive lots of 30 rolls. Tension drifts gradually, and each lot has a shared, unobserved effect on defect probability. The feature vector available to the model contains tension and vibration only. The chronological split keeps all rolls from each lot together.

| Role | Lots (zero-based) | Rolls | Defective rolls |
|---|---|---:|---:|
| Fit scaler and logistic regression | 0–35 | 1,080 | 197 |
| Choose empirical threshold | 36–47 | 360 | 73 |
| Evaluate the frozen policies | 48–59 | 360 | 80 |

Before reading the results, predict how the false-alarm and miss counts should move when the threshold falls. Decide which two simple policies should be included as references. Use the same trained estimator for the validation and test probabilities. Refitting it after threshold selection could change the probability scale.

## Reproduce the comparison

From the repository root, run `python capstone/inspection.py` after installing the course requirements. The script compares a fixed 0.50 threshold, the analytical cost threshold, a validation-selected threshold and two constant actions. On the validation lots it searches thresholds 0.01 through 0.99 in increments of 0.01. Ties go to the largest threshold, which has the smaller or equal inspection count. The selected threshold is 0.17.

| Test policy | Rolls inspected | False alarms | Misses | Loss per roll |
|---|---:|---:|---:|---:|
| Inspect none | 0 | 0 | 80 | 1.778 |
| Inspect all | 360 | 280 | 0 | 0.778 |
| Threshold 0.50 | 38 | 19 | 61 | 1.408 |
| Cost rule, threshold 1/9 | 250 | 175 | 5 | 0.597 |
| Validation threshold 0.17 | 192 | 126 | 14 | 0.661 |

Switching from the validation threshold to the cost rule adds 58 inspections. The table shows 49 additional false alarms and nine fewer misses. The loss drops by $(8\times9-49)/360=23/360$ per roll. The validation-selected rule minimized measured loss on the middle 12 lots. Finite samples can reverse the ordering on the final 12. Report all prespecified policies and retain the test set's role as a one-time evaluation.

## Would the change be approved?

Average loss falls by 23 units on 360 rolls when the lower threshold is used. Pair the decisions before proposing a change. The lower threshold corrects nine missed defects and turns 49 previously correct passes into unnecessary inspections. In the release exercise the relevant question is how much evidence 12 production lots provide for limiting these losses in subsequent use. Record the incumbent, proposed action, extra workload, protected outcome and reviewer. [Paired policy audit and worked decision](../lectures/10-governed-updates.md)

## Student submission

Submit a two-page technical note with the population, the decision time, the split, both baselines and the false-alarm/miss trade-off. Include one reconstructed calculation and discuss whether the result warrants a trial on a different weaving line. Supply the command you ran and identify one assumption that could change the decision.

1. Work out the confusion matrix and precision for the validation-selected policy on the test lots. Explain the operational meaning of the denominator.
2. Suppose at most one third of the 30 rolls in each lot can be inspected and all scores for that lot are available together. Define a decision policy, a tie rule and an evaluation protocol.
3. Explain how you would estimate uncertainty about the loss difference across future lots. What additional data would help if time drift continued?

## Worked discussion

1. True positives are $80-14=66$. True negatives are $280-126=154$. Precision is $66/192=0.344$. Among the 192 inspected rolls, 66 are defective under the reference examination. Recall is $66/80=0.825$.
2. With homogeneous costs, rank rolls within the lot by decreasing predicted probability. Inspect at most the first ten with a positive expected benefit. Break ties using a stable identifier fixed before label access. Choose or validate the complete rule on development lots, then evaluate on untouched future lots. Report adherence to the per-lot cap alongside error counts and loss. If a decision must be made before the rest of the lot arrives, ranking a completed lot would use future information.
3. Compute paired policy losses for each lot so that both rules face the same rolls. A lot-level bootstrap estimates uncertainty under approximately independent, exchangeable lots. Persistent temporal dependence or drift calls for temporally ordered evaluations and an explicit forecast horizon. A handful of final lots cannot establish robustness to changes in sensors or product mix. A prospective run across additional lots, shifts and lines would test those claims.
