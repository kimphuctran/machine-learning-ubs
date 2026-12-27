# 4. Validation that matches the prediction task

A laboratory exports 10 spectra for each of 100 parts. A random split of its 1,000 spectra can place measurements of a single part on both sides. A classifier may recognize the part from its repeated measurement pattern. If the intended use is to classify a new part, that split evaluates an easier question. The definition of “a new case” determines the validation design.

## Constructing a test that deployment could produce

Start with the intended prediction unit, the unit of dependence and the order in which information arrives.

| Deployment question | An appropriate holdout | A detail to check |
| --- | --- | --- |
| How well will the system score a new independently sampled part? | Hold out parts, keeping their replicate spectra together. | Compute the metric at the unit that receives a decision. |
| How well will a fitted rule score production next month? | Train on earlier observations, test on a later period. | At each training cutoff, only use labels already available. |
| How well will the system transfer to a new machine? | Hold out whole machines. | Report performance by machine and the number of test machines. |

Training data fit parameters. Validation data choose methods, hyperparameters and thresholds. A final test estimates the performance of the resulting procedure on fresh cases. If only a modest dataset is available, nested cross-validation can evaluate a tuning procedure. For each outer fold, choose hyperparameters using only its training portion through inner resampling. Refit on that outer training portion using the selected settings, then score its untouched outer test fold. Use split rules reflecting the same deployment question in both loops. Outer-fold predictions evaluate models trained on fewer cases than the eventual final model.

Every data-dependent preprocessing step belongs inside the fitted procedure. For example, fit an imputer, a scaler, feature selection and a classifier on each training fold, then apply those fitted operations to its validation fold. Calculating the mean on all rows gives the training process information about held-out inputs. Selecting features with all labels can directly leak the outcome. A fixed transformation such as converting grams to kilograms has no fitted parameter.

## Reading a confusion matrix in operational units

Consider an illustrative development sample of 200 panels. Inspection decisions use two candidate score thresholds, with A lower than B. Both candidates see the same 20 defective and 180 sound panels.

| Rule | True positives | False positives | False negatives | True negatives | Accuracy | Precision | Recall |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 16 | 24 | 4 | 156 | 0.86 | 0.40 | 0.80 |
| B | 12 | 6 | 8 | 174 | 0.93 | 0.667 | 0.60 |

Precision answers “Among panels sent to inspection, what fraction were defective?” Recall answers “Among defective panels, what fraction were found?” Lowering the threshold from B to A sends 22 additional panels to inspection and finds 4 additional defects. If a false alarm costs one unit and a missed defect costs eight, empirical cost per panel is

$$
\widehat C=\frac{FP+8FN}{200}.
$$

Rule A costs $(24+8\cdot4)/200=0.28$ units per panel. Rule B costs $(6+8\cdot8)/200=0.35$. Always passing would achieve accuracy 0.90 and cost 0.80. A workshop able to inspect only 30 panels in this sample could use B, which flags 18 panels, but could not use A as written, which flags 40. An average budget and a strict per-shift capacity may require different decision rules.

Choosing A after inspecting these figures uses the sample for development. Reserve fresh panels for the final estimate. Preserve the scores and true labels so changes in threshold can be evaluated without refitting the classifier.

## Ranking, calibration and uncertainty

An ROC curve traces true-positive rate versus false-positive rate as the threshold varies. In the binary case its area equals the probability that a random positive receives a higher score than a random negative, plus half the probability of a tie. A strictly increasing transformation preserves ranking while changing numerical probabilities. To evaluate probability forecasts, also inspect calibration and use a proper score such as the Brier score.

$$
\mathrm{Brier}=\frac{1}{n}\sum_{i=1}^n(p_i-y_i)^2.
$$

Precision depends on defect prevalence, even at fixed recall and false-positive rate. A validation set enriched with defective parts can make the precision appear much higher than operators will see. Report how the sample was constructed and the class counts. Compare models on the same held-out items. To quantify sampling uncertainty, resample independent units together with all of their predictions, preserving pairing between methods. With few machines or a single future period, present per-machine or per-period results and state what remains untested.

## One window, one machine, or one production campaign?

A false-alarm fraction on labelled windows and the chance that an operator receives at least one false alarm during a shift answer different questions. For $m$ independent healthy windows with constant flag probability $p$, the latter probability is $1-(1-p)^m$. At $p=0.01$ and $m=100$, it is about 0.634. Adjacent vibration windows may share a transient, and a sequential chart reuses past measurements. In either situation the independence calculation loses its justification. Resample whole machines or campaigns when that is the unit about which you need evidence. The monitoring practical measures the first alarm directly on complete synthetic trajectories. [Process-monitoring practical](../labs/05_process_monitoring.py)

## Exercises

1. For A and B, let the missed-defect cost be $r$ and the false-alarm cost be 1. For which $r$ is A cheaper? Give an operational interpretation of the boundary.
2. If the defect rate falls to 2% but B retains recall $0.60$ and false-positive rate $6/180$, estimate its precision.
3. A team tunes a classifier using five-fold cross-validation over 1,000 spectra. It fits its feature selector once on all 1,000 labelled spectra and reports its best fold-averaged score. Redesign the assessment for new parts.

## Worked answers

1. Compare total costs $24+4r$ and $6+8r$. A is cheaper when $r>4.5$, with a tie at $r=4.5$. Moving to A adds 18 false alarms for four avoided misses. Each avoided miss must justify the cost of 4.5 additional false alarms.
2. In 10,000 panels, expect 200 defects and about 120 true positives. Among 9,800 sound panels, expect $9{,}800(6/180)\approx327$ false positives. Precision is $120/(120+326.67)\approx0.269$. The development precision of 0.667 used a prevalence of 10%.
3. Allocate entire parts to a group holdout or to outer group folds. Fit the feature selector inside each inner training fold, tune using group-aware inner validation, refit on the outer training parts, and test on the outer held-out parts. If the factory routes a part using an aggregate of its spectra, predefine the aggregation or fit it inside the same procedure. Report part-level results.

## Further reading

James, Witten, Hastie and Tibshirani (2013), *An Introduction to Statistical Learning*, chapter 5, introduces validation and cross-validation. [Publisher's edition](https://doi.org/10.1007/978-1-4614-7138-7)

Hastie, Tibshirani and Friedman (2009), *The Elements of Statistical Learning*, chapter 7, examines training error, test error and model selection. [Publisher's edition](https://doi.org/10.1007/978-0-387-84858-7)
