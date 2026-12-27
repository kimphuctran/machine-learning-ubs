# 5. Nearest neighbours and kernel machines

A new vibration record arrives without a fault label. One way to classify it is to look up similar records. Another is to learn a boundary from records that constrain where the boundary can run. Both procedures depend on a choice of geometry. An engineer who changes the unit of rotational speed can change the prediction of either one.

## Whose observations count as neighbours?

Let $N_k(x)$ contain the $k$ training inputs closest to a query $x$. For binary labels $y_i \in \{0,1\}$, the local class fraction is

$$
\hat p_k(x)=\frac{1}{k}\sum_{i\in N_k(x)} y_i .
$$

Majority voting predicts class 1 when this fraction exceeds one half. For a continuous response, averaging the neighbours' measured responses gives a regression estimate. Distance weighting assigns larger weights to nearby observations. A reproducible implementation specifies what to do when two distances tie, and how to handle exact matches when weights involve inverse distance.

The size of the neighbourhood controls a trade-off. One neighbour preserves a sharp boundary but also reproduces an individual labelling error. Increasing $k$ averages away some sampling noise while extending the neighbourhood across a larger region. In sparse dimensions, a large neighbourhood can extend into a different operating regime.

## Worked example: a motor at 1,500 rpm

A query has speed 1,500 rpm and bearing temperature 60 °C. Training-set standard deviations are 100 rpm and 2 °C. The table shows the Euclidean distances after dividing each difference by its training standard deviation.

| Record | Speed (rpm) | Temperature (°C) | Inspection label | Scaled distance |
|---|---:|---:|---|---:|
| A | 1,500 | 62.0 | Fault | 1.000 |
| B | 1,560 | 60.0 | Normal | 0.600 |
| C | 1,600 | 60.5 | Normal | 1.031 |
| D | 1,440 | 62.4 | Fault | 1.342 |

For record C, the calculation is $\sqrt{(100/100)^2+(0.5/2)^2}=1.031$ to three decimals. The nearest scaled record, B, is normal. The nearest three are B, A and C, so the local fault fraction is $1/3$. Without scaling, A has a numerical distance of 2 and B a distance of 60. A one-neighbour prediction would then be a fault. Squaring revolutions per minute and degrees Celsius and adding them implicitly assigns arbitrary weights to the two instruments.

![Scaled speed and temperature differences with a circle through the third-nearest record.](../figures/neighbourhood-scaled.png)

*The circle centred on the query contains B and A and reaches C. These three neighbours contribute two normal labels and one fault label.*

Standard deviations provide one reproducible starting point. Different physical tolerances may justify other weights. Estimate any data-dependent scales inside each training fold. Record the distance to the $k$th neighbour as well as the vote. Three distant neighbours can agree even when a new machine operates far outside the training range.

## A margin fitted to labelled observations

Switch to labels $y_i\in\{-1,+1\}$. A linear support-vector machine (SVM) scores an input by $f(x)=w^\top x+b$ and chooses a sign. With the convention used below, its soft-margin objective is

$$
\min_{w,b}\ \frac{1}{2}\lVert w\rVert_2^2
       +C\sum_{i=1}^{n}\max(0,1-y_i f(x_i)).
$$

The quantity $y_i f(x_i)$ is the signed functional margin. Values at least 1 contribute zero hinge loss. Correctly classified observations can still incur a penalty when they lie close to the boundary. Holding the sample size fixed, increasing $C$ gives these penalties more weight. The two score levels $f(x)=\pm1$ lie $2/\lVert w\rVert_2$ apart for a nonzero $w$.

A kernel replaces an inner product in the fitted score. For the Gaussian radial basis function (RBF),

$$
K(x,x')=\exp(-\gamma\lVert x-x'\rVert_2^2),\qquad
f(x)=\sum_{i\in S}\alpha_i y_i K(x_i,x)+b .
$$

Here $S$ indexes training observations with nonzero dual coefficient. Each term in the sum carries a sign, while the closest observations in ordinary neighbour voting simply contribute their class counts. Raising $\gamma$ narrows each observation's influence. Increasing $\gamma$ when two correlated sensors both describe the same physical change can make the fitted boundary unnecessarily local.

## Choosing the classifier

Start with a scaling rule, a simple linear classifier and a validation split that reflects the intended deployment. Compare several $k$ values, then compare linear and RBF margins across a small joint grid of $C$ and $\gamma$. Keep preprocessing inside the fitted pipeline. If the model will be used on new motors, keep each motor in a single fold. For a new observation, the neighbour model must retrieve training records. An RBF SVM must evaluate its kernel against the retained support vectors. Both counts matter when sizing prediction time or memory.

An SVM score describes a side of the fitted boundary and a degree of separation. If a repair decision needs a probability, fit and evaluate a calibration map using predictions from data held out of model fitting.

## A one-class problem from wireless sensor networks

A wireless sensor network can collect a long baseline while confirmed faults remain rare. A one-class SVM estimates a region of support for baseline feature vectors. With a Gaussian kernel a common decision function has the form $f(x)=\sum_i \alpha_i K(x_i,x)-\rho$. A negative value places the observation outside the learned region. That observation may be faulty, or it may represent normal operation at a temperature missing from the training set. In a 2017 paper, Tran and colleagues investigated data-driven hyperparameter selection for this situation using neighbourhood information. [ATC 2017](https://doi.org/10.1109/ATC.2017.8167642)

A useful classroom check is to withhold one normal operating regime, measure how often it is flagged and then inspect the observations nearest the boundary. For example, 12 flags in 80 independently labelled healthy windows give an observed window-level false-alarm fraction of 15%. That fraction supplies no estimate of fault recall. Estimate recall on independently confirmed faults and track whether successive windows came from the same device. The device identifier, regime and denominator belong beside the score.

## Exercises

1. A fifth standardised record has Euclidean distance 2 from the query. Calculate its RBF similarity for $\gamma=0.25$ and $\gamma=1$. Which kernel is more local?
2. Three signed margins are $1.6$, $0.4$ and $-0.2$. Calculate each hinge loss and the contribution of the observations to the objective for $C=2$.
3. Suppose the four records in the table are repeated minute by minute on the same motors. Which split would investigate performance on a previously unseen motor?

## Worked answers

1. The squared distance is 4. The similarities are $\exp(-1)\approx0.368$ and $\exp(-4)\approx0.018$. At the same distance the larger $\gamma$ has already reduced the similarity to a much smaller value.
2. The losses are $0$, $0.6$ and $1.2$. Their total contribution is $2(1.8)=3.6$ before adding the weight penalty. The second observation has the correct predicted sign but falls inside the margin.
3. Assign entire motors to folds and learn the scaler on the training motors of each split. A random split of minute-level rows could put nearly identical observations on both sides. If each machine family has only one motor, this experiment also changes family when it changes motor.

## Further reading

- T. Hastie, R. Tibshirani and J. Friedman (2009), *The Elements of Statistical Learning*, 2nd edition, chapters 12 and 13. [Book site](https://hastie.su.domains/ElemStatLearn/)
- C. Cortes and V. Vapnik (1995), “Support-vector networks,” *Machine Learning* 20, 273–297. [Article](https://doi.org/10.1007/BF00994018)
