"""Select a random forest or a small neural network for digit recognition."""

import numpy as np
from sklearn.datasets import load_digits
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from threadpoolctl import threadpool_limits


def main():
    digits = load_digits()
    # Pixel intensities in this dataset have known range 0..16.
    X, y = digits.data / 16.0, digits.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, stratify=y, test_size=0.25, random_state=47
    )
    forest = RandomForestClassifier(n_estimators=100, random_state=48, n_jobs=1)
    network = MLPClassifier(
        early_stopping=True, validation_fraction=0.15, n_iter_no_change=15,
        max_iter=500, random_state=48, learning_rate_init=0.003,
    )
    candidates = [
        {"classifier": [forest], "classifier__max_depth": [6, None]},
        {"classifier": [network], "classifier__hidden_layer_sizes": [(24,), (64,)]},
    ]
    search = GridSearchCV(
        Pipeline([("classifier", forest)]), candidates, scoring="f1_macro",
        cv=StratifiedKFold(n_splits=3, shuffle=True, random_state=49),
    )
    with threadpool_limits(limits=1):
        search.fit(X_train, y_train)
        prediction = search.predict(X_test)
    print("Mean validation macro-F1")
    for params, score in zip(search.cv_results_["params"], search.cv_results_["mean_test_score"]):
        name = type(params["classifier"]).__name__
        setting = next((k.split("__")[1], v) for k, v in params.items() if "__" in k)
        print(f"  {name:23s} {setting[0]}={setting[1]}  score={score:.3f}")
    print(f"Selected classifier: {type(search.best_estimator_.named_steps['classifier']).__name__}")
    baseline = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
    print(f"Final evaluation on {len(y_test)} held-out digit images")
    for label, pred in [("Majority baseline", baseline.predict(X_test)), ("Selected model", prediction)]:
        macro_f1 = f1_score(y_test, pred, average="macro", zero_division=0)
        print(f"  {label:18s} accuracy={accuracy_score(y_test, pred):.3f}  macro-F1={macro_f1:.3f}")

    errors = confusion_matrix(y_test, prediction, labels=np.arange(10))
    np.fill_diagonal(errors, 0)
    if errors.max():
        actual, predicted = np.unravel_index(errors.argmax(), errors.shape)
        print(f"One most frequent error: {errors.max()} image(s) of {actual} predicted as {predicted}.")
        image_index = np.flatnonzero((y_test == actual) & (prediction == predicted))[0]
        pixels = np.rint(16 * X_test[image_index]).astype(int).reshape(8, 8)
        print("Pixel intensities of the first such image (0=dark, 16=bright):")
        print(pixels)


if __name__ == "__main__":
    main()
