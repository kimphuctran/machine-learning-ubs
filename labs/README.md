# Python practicals

Each practical asks students to make one modelling choice, defend how it was validated and interpret an unfamiliar case. The printed figures below come from the supplied fixed seeds and dependency versions. The small datasets make it possible to inspect predictions individually.

## Running the practicals

From the repository root, activate a Python 3.12 virtual environment and run:

```bash
python -m pip install -r requirements.txt
python labs/01_regression.py
python labs/02_classification.py
python labs/03_trees_and_networks.py
python labs/04_pca_clustering.py
```

The four core programs run independently and offline once the dependencies are installed. The digit images ship with scikit-learn. The other datasets are generated in the corresponding script. Every example prints its selection criterion and its final results to the terminal.

When you extend a practical, decide on the comparison and metric before inspecting the holdout. Use training folds to explore your changes. If you have already used the holdout to guide a revision, treat it as development data when you report that revision.

## 1. Which coating probes carry useful signal?

**Connects to lectures 1, 2 and 4.** Each specimen has a continuous thickness target in micrometres. Thirty probes observe six latent process variables, and groups of five measure nearly the same quantity. The script compares a training-mean baseline, ordinary least squares and ridge. Five-fold cross-validation selects ridge's penalty on 135 training specimens. Standardization is refitted inside each fold.

1. Before you run the script, predict what would happen if two probes measured exactly the same signal. Could least squares separate their individual contributions?
2. Tabulate the six validation RMSE values and the held-out RMSE for the three prespecified models. Express the improvement from the mean predictor to ridge in micrometres.
3. Examine the signs of the first five OLS coefficients and add them. Compare with ridge. Which conclusion survives a change of estimator: the sign of a particular probe's coefficient or the direction of their joint association?

**Reference run.** The selected penalty is 10. On 45 held-out specimens the RMSE values are 3.942 (mean), 1.888 (OLS) and 1.843 (ridge). The five OLS coefficients span −4.21 to 3.89 and sum to 3.35. Ridge gives five positive coefficients summing to 3.28. A coordinated one-standard-deviation increase across this group produces a similar fitted change, even though the conditional coefficient of an individual probe varies substantially.

## 2. What does 74% accuracy mean on a curved boundary?

**Connects to lectures 3, 4 and 5.** The two synthetic classes form noisy interlocking arcs; the positive class has fewer observations. A linear logistic classifier and a nearest-neighbour classifier use the same folds. Both receive features standardized within each training fold.

1. Use the class counts to calculate the accuracy, positive-class recall and balanced accuracy of always predicting class 0.
2. Select a model using the five-fold mean balanced accuracy. What property of the features can a nearest-neighbour rule exploit that a logistic model with these two raw coordinates misses?
3. Reconstruct the selected model's two class recalls and balanced accuracy from its test confusion counts. How would a preference for detecting class 1 change the criterion for model selection?

**Reference run.** Eleven neighbours give a validation balanced accuracy of 0.960. On 170 holdout observations the majority rule has accuracy 0.735 and zero recall for class 1. With 121 true negatives, 4 false positives, 6 false negatives and 39 true positives, the selected model has balanced accuracy 0.917. Multiplying one coordinate by 30 changes Euclidean distances before standardization. As a training-only extension, remove the scaler and compare the resulting fold scores.

## 3. Forest or neural network for handwritten digits?

**Connects to lectures 4, 6 and 8.** Each input is an 8 × 8 image flattened into 64 features. Dividing by the known maximum intensity of 16 puts all pixels on one scale. Three-fold cross-validation compares two forest depth settings and two single-hidden-layer MLP widths by macro-F1. Each MLP reserves 15% of its own training fold for early stopping. The test set contains 450 images.

1. Rank the four validation scores. What does increasing the allowed tree depth change? Which candidate family is most sensitive to the proposed change in capacity on this run?
2. Compare the selected model's macro-F1 with the majority baseline. Explain why macro-F1 gives low scores to a classifier that predicts only one of ten digits.
3. Examine the printed 8 × 8 array for a misclassified digit. Name one plausible source of ambiguity observable from the pixels. Explain what additional grouping information you would need to evaluate performance on entirely unseen writers.

**Reference run.** The unrestricted-depth forest achieves validation macro-F1 0.974 and test macro-F1 0.978, against 0.019 for the majority baseline on the test set. The test set contains two images of 5 classified as 9. These figures describe an image-level split of this small dataset.

## 4. Can operating regimes be recovered without their labels?

**Connects to lectures 1, 4 and 7.** Four synthetic sensors with different units observe two latent process variables. Fit the scaler and two-component PCA on the 450 training observations. Fit k-means in score space and choose the number of clusters by training silhouette, measured in the same four-dimensional standardized space for every candidate. Synthetic regime labels are revealed only for the final external comparison.

1. Add the first two explained-variance fractions. Give a reason a high retained fraction alone cannot guarantee successful clustering.
2. Compare the mean squared distances on the 150 holdout cases when represented by a global training mean, the nearest learned centroid and the two-component reconstruction. Why can a two-coordinate reconstruction retain more detail than one discrete cluster ID?
3. A colleague renumbers every cluster. Which of the reported scores change, and why? Explain why direct equality between class IDs and cluster IDs would give a misleading assessment.

**Reference run.** The components retain 0.993 of the training variance. Training silhouettes select three clusters (0.718). Held-out squared distortion per standardized sensor falls from 1.113 for the global centre to 0.130 for the learned centroids. PCA reconstruction error is 0.008 in the same units. The adjusted Rand index is 1.000 against the deliberately well-separated synthetic labels. As a training-only extension, increase the within-regime spread and examine how the silhouette and centroids respond.

## Industrial extension practicals

5. Run `python labs/05_process_monitoring.py`. Change only the scale used to standardise the synthetic sensor readings. Reconstruct the chance of a first alarm in 250 batches and explain the role of paths that did not signal.
6. Run `python labs/06_policy_audit.py`. Compare joint and conditional fractions of previously correct decisions lost. Run again with `--authorize` and explain why a reviewer's consent alone cannot make the measured evidence sufficient.
7. Run `python labs/07_vibration_orders.py`. Locate a known order of a rotating machine at two shaft speeds. Explain the fixed-band detector's simultaneous loss of false and true positives at high speed, then specify a check for missing or unreliable tachometer readings.

Each extension is independently runnable after the course dependencies are installed. Compare the output with the worked [monitoring chapter](../lectures/09-industrial-monitoring.md), [policy audit](../lectures/10-governed-updates.md) or [spectral case](../cases/vibration.md). All three use generated teaching data.

## What to hand in

For each practical, submit the run command, a table identifying training/validation/test quantities, one calculation reconstructed from the printed output, and a short answer to the interpretation questions. For an extension, record the parameter or model changed and identify which data guided that change.
