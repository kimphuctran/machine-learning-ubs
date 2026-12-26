"""Recover operating regimes without using their synthetic labels for fitting."""

import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits


def make_process_data(seed=63):
    rng = np.random.default_rng(seed)
    centres = np.array([[-2.2, -1.0], [2.4, -0.8], [0.2, 2.4]])
    regimes = rng.choice(len(centres), size=600, p=[0.35, 0.4, 0.25])
    latent = centres[regimes] + rng.normal(0, 0.55, size=(len(regimes), 2))
    loadings = np.array([[1.0, 0.0], [0.9, 0.1], [0.0, 1.0], [0.4, -0.8]])
    signals = latent @ loadings.T + rng.normal(0, 0.2, size=(len(regimes), 4))
    sensors = signals * [1, 100, 4, 30] + [10, 800, 70, 400]
    return sensors, regimes


def main():
    sensors, regimes = make_process_data()
    train, test = train_test_split(np.arange(len(sensors)), test_size=0.25, random_state=64)
    scaler = StandardScaler().fit(sensors[train])
    X_train, X_test = scaler.transform(sensors[train]), scaler.transform(sensors[test])
    pca = PCA(n_components=2, svd_solver="full").fit(X_train)
    Z_train, Z_test = pca.transform(X_train), pca.transform(X_test)
    fractions = pca.explained_variance_ratio_
    print(f"PCA training variance fractions: {fractions.round(3)} (sum={fractions.sum():.3f})")

    candidates = []
    print("Training silhouettes evaluated in the same four-dimensional standardized space")
    with threadpool_limits(limits=1):
        for k in [2, 3, 4, 5]:
            fitted = KMeans(n_clusters=k, n_init=20, random_state=65).fit(Z_train)
            score = silhouette_score(X_train, fitted.labels_)
            candidates.append((score, fitted))
            print(f"  k={k}: {score:.3f}")
    _, winner = max(candidates, key=lambda pair: pair[0])
    clusters = winner.predict(Z_test)
    reconstructed = pca.inverse_transform(Z_test)
    centroids = pca.inverse_transform(winner.cluster_centers_[clusters])
    # Report distortion in one common space for both cluster and one-centre predictors.
    one_centre_mse = np.mean((X_test - X_train.mean(axis=0)) ** 2)
    cluster_mse = np.mean((X_test - centroids) ** 2)
    pca_mse = np.mean((X_test - reconstructed) ** 2)
    print(f"Selected k={winner.n_clusters}; evaluation on {len(test)} held-out observations")
    print(f"  One training centre, mean squared distortion per sensor: {one_centre_mse:.3f}")
    print(f"  Selected centroids, mean squared distortion per sensor:  {cluster_mse:.3f}")
    print(f"  PCA reconstruction, mean squared error per sensor:       {pca_mse:.3f}")
    print(f"  Adjusted Rand index against withheld synthetic regimes:  {adjusted_rand_score(regimes[test], clusters):.3f}")


if __name__ == "__main__":
    main()
