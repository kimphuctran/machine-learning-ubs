# 7. Principal components and clustering

Two sensors mounted on the same frame can move together as the machine warms up. Principal component analysis (PCA) asks which directions account for the observed variation. Clustering asks whether a collection of observations can be represented by a small number of prototypes. Both procedures can use squared Euclidean distance, but they discard information in different ways.

## A direction that retains variance

Arrange $n$ observations in a matrix $X$ with one row per observation. Subtract the training mean of each column to form $X_c$. Let $S=X_c^\top X_c/(n-1)$ be the sample covariance matrix. For a unit direction $v$, the projected score of observation $i$ is $v^\top(x_i-\bar x)$ and the variance of all scores is $v^\top S v$. The first principal direction solves

$$
\max_{v^\top v=1} v^\top S v .
$$

Using a multiplier gives $Sv=\lambda v$. The largest eigenvalue maximises the variance. Further directions are eigenvectors orthogonal to earlier ones, ordered by decreasing eigenvalue. An eigenvector and its negative describe the same axis. A sign reversal changes the score sign and leaves reconstructed observations unchanged.

For the first $q$ orthonormal directions in the columns of $V_q$, the reconstruction is

$$
\hat x=\bar x+V_qV_q^\top(x-\bar x).
$$

The fraction of variance retained is $\sum_{j=1}^{q}\lambda_j/\sum_{j=1}^{p}\lambda_j$ when total variance is positive. High retained variance describes reconstruction in the chosen units. Defect information may lie in a small difference between nearly redundant sensors and have low variance.

## Worked example: common motion and sensor disagreement

Four centred two-sensor records, already expressed in comparable units, are $(-2,-1)$, $(-1,-2)$, $(1,2)$ and $(2,1)$. Their mean is zero, and

$$
S=\frac{1}{3}\begin{pmatrix}10&8\\8&10\end{pmatrix}.
$$

The common-motion direction $v_1=(1,1)^\top/\sqrt{2}$ has eigenvalue 6. The disagreement direction $v_2=(1,-1)^\top/\sqrt{2}$ has eigenvalue $2/3$. Thus the first component retains $6/(6+2/3)=0.90$ of the sample variance.

For $(2,1)$, the first score is $3/\sqrt{2}$ and the one-component reconstruction is $(1.5,1.5)$. The squared residual length is $0.5$. Compare a new observation $(4,-4)$: its first score is zero, the same as the mean's score. Its squared residual length is 32. A monitor that checks only the retained score would miss this large sensor disagreement. Retaining a residual statistic alongside projected scores preserves this distinction.

![Four training records projected onto their first principal axis and a new record projected to the origin.](../figures/pca-sensor-residuals.png)

*The dashed segments are the changes discarded by one-component reconstruction. The new record has the same first-component score as the training mean and a much larger residual than any training record.*

Scaling a feature before PCA changes what counts as a large reconstruction error. When units differ, choose between physical tolerances, standard deviations and unscaled measurements on substantive grounds. Record the choice and apply the training means and scales to subsequent observations.

## Replacing observations by prototypes

For a fixed $k$, k-means assigns each point to a centroid and minimises the within-cluster sum of squares, also called inertia,

$$
J=\sum_{i=1}^{n}\lVert x_i-\mu_{c_i}\rVert_2^2 .
$$

Lloyd's algorithm alternates two minimisations. With fixed centres it assigns each point to a nearest centre. With fixed memberships it replaces each nonempty centre by the mean of that cluster. Each step can only reduce or preserve the objective. Initialisation still matters because the algorithm may settle at a local optimum. Several initialisations and a rule for empty clusters make the procedure easier to reproduce.

For the four sensor records, start two centres at $(-2,-1)$ and $(2,1)$. The first two records join the first centre and the last two join the second. Updating gives $(-1.5,-1.5)$ and $(1.5,1.5)$. Each observation has squared distance $0.5$ to its assigned centre. The inertia is 2. A single centroid at zero gives inertia 20. These two centres describe low and high common motion. The inspection team would need independent operating logs to associate them with any named machine state.

## Choosing a representation

The input metric controls the answer. Concatenating ten highly correlated vibration channels with one temperature channel gives the vibration group many ways to contribute to squared distance. Projecting before clustering can reduce redundant variation but may erase a small cluster separated along a low-variance direction. Compare assignments and distances in physically meaningful coordinates.

For $k$-means, inertia alone will favour ever more centres. Compare stability across independent batches, inspect cluster sizes, and test whether the prototypes aid a concrete downstream task. On a new batch, keep the fitted transformation and centres fixed when evaluating their transportability. Cluster numbers are arbitrary identifiers, so compare partitions up to a permutation of labels.

## Which change can the representation reveal?

A retained PCA score and a reconstruction residual answer separate questions. The first can follow common sensor motion; the second can expose loss of agreement. A spectral representation has an analogous engineering choice: a fixed band records power at given frequencies, whereas a band centred on a shaft order follows a component as speed changes. On a new machine a representation can be calculated exactly and still miss the operational fault of interest. In the vibration case, predict the two band centres for a 13 Hz shaft before looking at the spectra. Then identify which physical measurement would make the second representation unavailable. [Worked vibration case](../cases/vibration.md)

## Exercises

1. Compute both principal scores for $(1,2)$. What is its one-component squared reconstruction error?
2. Suppose a fault occurs only when the two sensors differ by more than 3 in absolute value. Which principal direction directly measures that condition? Write a threshold in its score.
3. Half of a data set is duplicated exactly and k-means is fitted again. Is the unchanged set of distinct observations sufficient to guarantee the same centroids? Explain.

## Worked answers

1. The scores are $3/\sqrt{2}$ and $-1/\sqrt{2}$. The first component reconstructs $(1.5,1.5)$. The discarded score squared is $1/2$, equal to the squared reconstruction error.
2. With the sign convention above, the second score is $(x_1-x_2)/\sqrt{2}$ for these centred sensor records. The rule becomes $|v_2^\top x|>3/\sqrt{2}$. Keeping only the dominant component erases the information needed for this particular rule.
3. No. Duplicated observations receive more weight in the sum of squares. Even for a fixed membership, duplicating one point in a cluster generally shifts the mean towards it. Counting one row per batch and counting one row per minute can therefore produce different prototypes.

## Further reading

- T. Hastie, R. Tibshirani and J. Friedman (2009), *The Elements of Statistical Learning*, 2nd edition, chapter 14. [Book site](https://hastie.su.domains/ElemStatLearn/)
- I. T. Jolliffe and J. Cadima (2016), “Principal component analysis: a review and recent developments,” *Philosophical Transactions of the Royal Society A* 374, 20150202. [Article](https://doi.org/10.1098/rsta.2015.0202)
