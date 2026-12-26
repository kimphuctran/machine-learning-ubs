# 6. Decision trees, forests and boosting

An inspection engineer wants a short sequence of questions to identify high-risk batches. A tree can ask about temperature before it asks about pressure, so the role of pressure may differ between temperature ranges. The split chosen at the root influences every observation below it. A small change in the sample can therefore change the shape of the whole fitted tree.

## How a split earns its place

At a node containing $m$ observations, let $p_c$ be the fraction belonging to class $c$. The Gini impurity and the gain from a candidate split are

$$
G=1-\sum_c p_c^2,\qquad
\Delta G=G_{\rm parent}-\frac{m_L}{m}G_L-\frac{m_R}{m}G_R .
$$

Gini impurity equals the probability of drawing two different labels when sampling twice independently from the node's empirical class distribution. A pure node has impurity zero. A greedy classification tree searches candidate thresholds and features for a large positive gain. For regression with squared error, the leaf prediction is the average response and a split is evaluated by the reduction in the sum of squared deviations from the two leaf means.

## Worked example: temperature and rejected batches

These eight illustrative batches were inspected after curing. The target is 1 for a rejected batch.

| Temperature (°C) | 64 | 66 | 67 | 70 | 72 | 75 | 78 | 81 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rejected | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |

Four batches were rejected, giving a parent impurity of $1-0.5^2-0.5^2=0.5$. A threshold of 71 °C leaves one rejection among four cooler batches and three among four hotter batches. Both child nodes have Gini impurity $1-(1/4)^2-(3/4)^2=0.375$. The weighted gain is $0.125$.

Consider 66.5 °C as an alternative. The two cooler batches are both accepted. The other six include four rejections and have impurity $4/9$. The gain is $0.5-(6/8)(4/9)=1/6$, so the second threshold wins this pairwise comparison. If a minimum leaf size of three is required, 66.5 °C is ineligible. A single rejected batch added at 65 °C would also change its apparent advantage. The fitted threshold is an estimate with sampling uncertainty. Testing a new temperature setting requires a process experiment or other evidence about intervention effects.

## Regularising a tree

Minimum leaf size, maximum depth and pruning all limit the partition. Deep trees can create leaves with one batch and report probabilities of exactly zero or one. Record leaf counts when interpreting estimated risk. In cost-complexity pruning, candidate subtrees trade training loss against leaf count through $R(T)+\alpha |T|$, where $|T|$ denotes the number of terminal nodes and $R$ is an appropriately scaled training loss. Select the stopping or pruning parameter on validation data. A split learned from a post-inspection code can give a large gain while being unusable when the batch first reaches the checkpoint.

## Why average trees?

Bagging fits trees on bootstrap resamples and averages predictions. In the common random-forest construction, each split also draws a random subset of features to consider. This prevents a single strong sensor from controlling the top split of every tree. To see the role of dependence, suppose scalar tree predictions at a fixed input have variance $\sigma^2$ and every pair has correlation $\rho$. The variance of the mean of $B$ such predictions is

$$
\operatorname{Var}(\bar f)=\sigma^2\left(\rho+\frac{1-\rho}{B}\right).
$$

This follows by adding the $B$ individual variances and $B(B-1)$ ordered covariances and dividing by $B^2$. The example is an idealisation that explains why decorrelation matters. As $B$ increases, a common source of error persists. Out-of-bag predictions for a row use trees whose resamples omitted it. If other rows from the same batch enter those trees, their out-of-bag error can still be optimistic for deployment on new batches.

## Boosting fits corrections in sequence

For squared loss, gradient boosting starts from the training mean $F_0$ and repeatedly fits a small tree $h_m$ to the residuals $y_i-F_{m-1}(x_i)$. A learning rate $\nu$ controls the step size,

$$
F_m(x)=F_{m-1}(x)+\nu h_m(x).
$$

For other differentiable losses the target is the negative loss derivative with respect to the current score. Fitting trees to residual structure can recover interactions missed by a shallow model, but repeated updates can also fit noise. Select depth, learning rate and number of boosting steps on the development data. For an inspection report, trace the path in a single tree and compare held-out performance with the ensembles. Feature importance from a forest measures how the fitted model uses its inputs. Correlated substitute sensors can exchange importance, and a high rank alone offers no intervention prescription.

## Exercises

1. Compute the gain for a threshold of 77 °C and compare it with the gain at 71 °C.
2. At a fixed input, individual tree predictions have variance 4 and pairwise correlation 0.25. Calculate the variance of the mean of 10 trees and its limiting value as the number grows.
3. Three training responses are 8, 11 and 14. A boosting tree puts the first response in one leaf and the other two in another. Compute the predictions after one update from the mean at $\nu=0.2$.

## Worked answers

1. The left group has three rejections among six and the right group one among two. Each impurity is 0.5. The gain is zero, whereas the 71 °C split reduces impurity by 0.125.
2. The variance is $4(0.25+0.75/10)=1.30$. Under the stated correlation model the limit is $4(0.25)=1$.
3. The starting prediction is 11, and the residuals are $-3,0,3$. The least-squares updates are the leaf means $-3$ and $1.5$. The predictions become $11-0.6=10.4$ for the first observation and $11+0.3=11.3$ for the other two.

## Further reading

- T. Hastie, R. Tibshirani and J. Friedman (2009), *The Elements of Statistical Learning*, 2nd edition, chapters 9, 10 and 15. [Book site](https://hastie.su.domains/ElemStatLearn/)
- L. Breiman (2001), “Random forests,” *Machine Learning* 45, 5–32. [Article](https://doi.org/10.1023/A:1010933404324)
