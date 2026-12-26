# 0. Python for a first learning experiment

A matrix of measurements becomes useful only after we decide what one row means, what is known at prediction time, and what the program must return for a new row. This practical introduction builds a complete predictor in a few lines. You will be able to check its answer by hand before meeting the same pattern in scikit-learn.

## Records, features and targets

Four specimens pass through a coating line at different speeds. Each row describes one specimen. Speed and temperature are recorded before the laboratory measures thickness. Use micrometres for thickness throughout. The numbers are illustrative.

| Specimen | Speed (m/min) | Bath temperature (°C) | Thickness (µm) |
|---|---:|---:|---:|
| A | 10 | 60 | 18 |
| B | 12 | 60 | 17 |
| C | 14 | 62 | 15 |
| D | 16 | 62 | 14 |

Python stores a sequence in a list. A NumPy array adds a shape and vector operations. In scikit-learn the feature matrix convention is samples by features. The response for a single continuous target is usually one-dimensional.

```python
import numpy as np

X = np.array([[10, 60], [12, 60], [14, 62], [16, 62]], dtype=float)
y = np.array([18, 17, 15, 14], dtype=float)
print(X.shape, y.shape)          # (4, 2) (4,)
print(X[2, 0], y[2])            # speed and thickness for C
print(X[:, 0].mean())           # mean speed across these four rows
```

Indices start at zero. The colon selects all rows of one column. The expression `X[2]` has shape `(2,)`, whereas `X[2:3]` has shape `(1, 2)`. Use the latter to predict for one specimen with a scikit-learn estimator. Check the match between rows in the feature matrix and entries in the target after filtering or sorting.

## Write a predictor and a scoring function

Take A–C as the training set and keep D apart for a first check. This split lets us inspect every calculation. Its single held-out observation is much too small for a performance claim. The training-mean predictor is a sensible reference under squared error. Write the two steps separately so that the test target only enters when computing the score.

```python
def rmse(observed, predicted):
    observed = np.asarray(observed, dtype=float)
    predicted = np.asarray(predicted, dtype=float)
    if observed.shape != predicted.shape:
        raise ValueError("Observed and predicted arrays must have the same shape.")
    return np.sqrt(np.mean((observed - predicted) ** 2))

X_train, X_test = X[:3], X[3:]
y_train, y_test = y[:3], y[3:]
baseline = np.full(y_test.shape, y_train.mean())
print(baseline, rmse(y_test, baseline))  # [16.666...] and 2.666... µm
```

Array shapes matter even when the code runs. Subtracting a column of shape `(n, 1)` from a vector of shape `(n,)` produces an $n$ by $n$ array through broadcasting. That quantity compares every observed value with every prediction. The shape check protects the intended specimen-by-specimen comparison.

## Fit a line using one feature

Hold the temperature column aside for this exercise. Keeping the slice two-dimensional gives the model one feature column. The estimator learns an intercept and slope on the three training specimens. Reuse those coefficients for D.

```python
from sklearn.linear_model import LinearRegression

line = LinearRegression().fit(X_train[:, :1], y_train)
prediction = line.predict(X_test[:, :1])
print(line.coef_[0], line.intercept_)  # -0.75, 25.666...
print(prediction, rmse(y_test, prediction))
```

The mean training speed is 12 and the mean thickness is $50/3$. The least-squares slope is $-6/8=-0.75$ µm per m/min. At speed 16 the predicted thickness is $41/3$ µm and the single absolute error is $1/3$ µm. This row's error favours the line. Speed 16 also lies beyond the training range, so the estimate relies on extrapolation. Extra observations near the target speeds would give a more informative assessment.

## From a script to an experiment

Save the three code blocks in order and run the file with Python. Before extending the example, write down the outcome, its units, the time of prediction and the independent unit you hope to generalize to. Where rows share a lot, keep them together if the intended prediction is for future lots. A fixed seed makes randomized operations repeatable. It cannot turn a poor split into evidence about a new line.

## Exercises

1. An engineer prints `X[:, 1]` and sees four values. Which measurement, unit and shape should appear? How can the engineer keep one column while retaining two dimensions?
2. Predict thickness for a specimen at 12 m/min from the line. Is the difference from specimen B a data error?
3. Append the final laboratory reading as a third column of `X`. Why could validation appear nearly perfect even on different specimens?

## Worked answers

1. The bath temperatures are 60, 60, 62 and 62 °C. The array has shape `(4,)`. The slice `X[:, 1:2]` retains the column dimension and has shape `(4, 1)`.
2. The prediction is $25\tfrac{2}{3}-0.75(12)=16\tfrac{2}{3}$ µm. Specimen B measures 17 µm. A nonzero residual is expected when a fitted line summarizes several observations.
3. The added column is the response itself. A future specimen has no laboratory result at decision time, so that column cannot be supplied when forecasting. Include only measurements available before the prediction.

## Further reading

The [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html) covers array shape, slicing and broadcasting. The [scikit-learn introductory guide](https://scikit-learn.org/stable/getting_started.html) introduces fitting, prediction and pipelines.
