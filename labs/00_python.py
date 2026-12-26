"""Run the three worked Python examples from the introductory unit in order."""

import numpy as np

X = np.array([[10, 60], [12, 60], [14, 62], [16, 62]], dtype=float)
y = np.array([18, 17, 15, 14], dtype=float)
print(X.shape, y.shape)          # (4, 2) (4,)
print(X[2, 0], y[2])            # speed and thickness for C
print(X[:, 0].mean())           # mean speed across these four rows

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

from sklearn.linear_model import LinearRegression

line = LinearRegression().fit(X_train[:, :1], y_train)
prediction = line.predict(X_test[:, :1])
print(line.coef_[0], line.intercept_)  # -0.75, 25.666...
print(prediction, rmse(y_test, prediction))
