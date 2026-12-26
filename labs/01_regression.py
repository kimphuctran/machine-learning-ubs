"""Estimate an illustrative coating thickness from correlated sensor readings."""

import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
from sklearn.model_selection import GridSearchCV, KFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def make_coating_data(seed=17):
    """Five probes per process variable see the same signal plus instrument noise."""
    rng = np.random.default_rng(seed)
    process = rng.normal(size=(180, 6))
    sensors = np.repeat(process, 5, axis=1) + rng.normal(0, 0.06, size=(180, 30))
    sensors += np.linspace(20, 100, 30)  # instrument offsets
    effects = np.array([3.0, -2.0, 0.9, 0.0, 0.0, 0.0])
    thickness = 50 + process @ effects + rng.normal(0, 1.8, size=180)
    return sensors, thickness


def main():
    X, y = make_coating_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=18
    )
    folds = KFold(n_splits=5, shuffle=True, random_state=19)
    search = GridSearchCV(
        make_pipeline(StandardScaler(), Ridge()),
        {"ridge__alpha": [0.01, 0.1, 1.0, 10.0, 100.0, 1000.0]},
        scoring="neg_root_mean_squared_error",
        cv=folds,
    )
    search.fit(X_train, y_train)
    print("Ridge selection on the training partition")
    for alpha, score in zip(
        search.cv_results_["param_ridge__alpha"], search.cv_results_["mean_test_score"]
    ):
        print(f"  alpha={alpha:7.2f}  mean validation RMSE={-score:.3f} micrometres")
    print(f"Selected alpha: {search.best_params_['ridge__alpha']:g}")

    ols = make_pipeline(StandardScaler(), LinearRegression()).fit(X_train, y_train)
    baseline = DummyRegressor(strategy="mean").fit(X_train, y_train)
    ridge = search.best_estimator_
    print(f"Final evaluation on {len(y_test)} held-out specimens")
    for label, model in [("Training mean", baseline), ("OLS", ols), ("Ridge", ridge)]:
        prediction = model.predict(X_test)
        rmse = root_mean_squared_error(y_test, prediction)
        mae = mean_absolute_error(y_test, prediction)
        print(f"  {label:14s}  RMSE={rmse:.3f}  MAE={mae:.3f} micrometres")

    print("Coefficients for the five probes observing the first process variable")
    for label, model in [("OLS", ols), ("Ridge", ridge)]:
        coefficients = model.steps[-1][1].coef_
        print(f"  {label:5s} {coefficients[:5].round(2)}  sum={coefficients[:5].sum():.2f}")
    print("Units: micrometres per training-standard-deviation change in one sensor.")


if __name__ == "__main__":
    main()
