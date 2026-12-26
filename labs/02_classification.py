"""Choose a decision boundary for a noisy, imbalanced two-dimensional sample."""

import numpy as np
from sklearn.datasets import make_moons
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def main():
    X, y = make_moons(n_samples=1000, noise=0.25, random_state=31)
    rng = np.random.default_rng(32)
    # Impose a known class imbalance before the split.
    minority = rng.choice(np.flatnonzero(y == 1), size=180, replace=False)
    keep = np.concatenate((np.flatnonzero(y == 0), minority))
    X, y = X[keep], y[keep]
    X[:, 1] *= 30  # represent the second feature in a different unit
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, stratify=y, test_size=0.25, random_state=33
    )

    model = Pipeline([("scale", StandardScaler()), ("classifier", LogisticRegression())])
    candidates = [
        {"classifier": [LogisticRegression()], "classifier__C": [0.1, 1, 10]},
        {"classifier": [KNeighborsClassifier()], "classifier__n_neighbors": [3, 11, 25]},
    ]
    search = GridSearchCV(
        model, candidates, scoring="balanced_accuracy",
        cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=34),
    )
    search.fit(X_train, y_train)
    print("Mean validation balanced accuracy")
    for params, score in zip(search.cv_results_["params"], search.cv_results_["mean_test_score"]):
        name = type(params["classifier"]).__name__
        setting = next((k.split("__")[1], v) for k, v in params.items() if "__" in k)
        print(f"  {name:23s} {setting[0]}={setting[1]:<3} {score:.3f}")

    winner = search.best_estimator_.named_steps["classifier"]
    print(f"Selected classifier: {winner}")
    majority = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
    print(f"Final evaluation on {len(y_test)} held-out observations")
    for label, fitted in [("Majority baseline", majority), ("Selected model", search)]:
        prediction = fitted.predict(X_test)
        tn, fp, fn, tp = confusion_matrix(y_test, prediction, labels=[0, 1]).ravel()
        accuracy = accuracy_score(y_test, prediction)
        balanced = balanced_accuracy_score(y_test, prediction)
        print(f"  {label:17s} accuracy={accuracy:.3f}  balanced accuracy={balanced:.3f}")
        print(f"    TN={tn}, FP={fp}, FN={fn}, TP={tp}; class-1 recall={tp / (tp + fn):.3f}")


if __name__ == "__main__":
    main()
