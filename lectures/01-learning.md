# 1. What should the machine learn?

A cutting workshop records the mass of offcuts after each production order. Before cutting starts, the planner knows the fabric width, the pattern family and the size of the order. The planner wants to reserve space for offcuts. What number should the system produce? Two planners with the same records may need different answers if a container overflow costs one of them much more.

## From a record to a prediction problem

Choose an observational unit, a prediction time, a target and a loss. For this workshop, a unit is one order. The prediction time is the release of its cutting plan. The response $Y$ is the kilograms of offcuts weighed when that order finishes. The vector $X$ contains measurements available at release. A predictor $f$ maps each possible $x$ to an action or a forecast $f(x)$. State the population too. “Next month's orders at this workshop” and “orders at a workshop using a different cutter” define different generalization questions.

The order identifier can help join tables and keep duplicate measurements together. The final waste-container weight would give an excellent retrospective fit but arrives after release. Audit availability at the level of data fields and timestamps before fitting. A table exported at the end of the month can silently replace a planned quantity with its final corrected value.

A supervised training sample contains input–response pairs. In an unsupervised question, such as finding groups of similar cutting plans, the inputs are observed and a reference response is absent. A cluster identifier can summarize plans. Its usefulness for predicting offcuts still requires evidence linking those groups to waste on fresh orders.

## Risk and the choice of a target

The population risk of a fixed predictor is the expected loss on the intended population. Its empirical counterpart averages the observed losses.

$$
R(f)=\mathbb E[L(Y,f(X))], \qquad \widehat R_n(f)=\frac1n\sum_{i=1}^{n}L(y_i,f(x_i)).
$$

For independent observations drawn from that population, the sample average estimates risk for a predictor chosen in advance. If the training data also choose $f$, a small training average can reward memorization. A fresh test set evaluates the fitted rule. For orders within a shared roll or production run, the split may need to hold out entire rolls or runs.

To find the best unconstrained prediction for a particular input $x$, minimize $\mathbb E[L(Y,a)\mid X=x]$ over $a$. Under squared error and a finite second moment, write $m(x)=\mathbb E[Y\mid X=x]$. Expanding the square gives

$$
\mathbb E[(Y-a)^2\mid X=x]=\operatorname{Var}(Y\mid X=x)+(m(x)-a)^2.
$$

The first term is uncertainty remaining after observing $x$. The second vanishes when $a=m(x)$. Under absolute error a conditional median minimizes risk. Moving a forecast slightly to the right increases the absolute errors of responses to its left and decreases those to its right. A median balances those two masses. When conditional means, medians and upper quantiles differ, the choice of loss changes the prediction target.

## A five-order calculation

Five comparable orders produced **2, 2, 3, 3 and 10 kg** of offcuts. Treat these five values as an empirical conditional distribution. Its mean is 4 kg and its median is 3 kg.

| Forecast | Mean squared error (kg²) | Mean absolute error (kg) |
| --- | ---: | ---: |
| 3 kg | $(1+1+0+0+49)/5=10.2$ | $(1+1+0+0+7)/5=1.8$ |
| 4 kg | $(4+4+1+1+36)/5=9.2$ | $(2+2+1+1+6)/5=2.4$ |

The 10 kg observation has a large influence on the mean. It might be a valid difficult order, a scale error or a change of pattern family. Inspect its provenance before altering the record. Verify the forecasts on fresh orders. These five training errors alone cannot establish the better rule for a future population.

## A baseline students can defend

Start with a predictor that ignores the features. Fit the training mean for squared loss or the training median for absolute loss. An incumbent planning rule makes a second useful baseline. Score the baseline and the learned rule on exactly the same held-out orders. Preserve individual losses so each difference refers to the same order. Check whether an average gain is concentrated in one unusually large order or one fabric family.

## Exercises

1. Reserving one kilogram too little costs three units, while one kilogram too much costs one unit. Find an optimal reservation under the five-order distribution. Give its expected cost.
2. A new pattern identifier is unique to each order. A lookup table fitted to the five records has zero training error. How would you define and evaluate its behaviour on the next order?
3. Half the validation orders use a narrow fabric, while 80% of target orders will. Within-family mean absolute errors are 1 kg for narrow and 4 kg for wide fabric. Estimate validation and target errors. State the assumption.

## Worked answers

1. The loss is $3\max(y-a,0)+\max(a-y,0)$. Its optimum is a conditional 0.75-quantile because the underage cost is three quarters of the total unit costs. Four of five observed orders produce at most 3 kg and only two produce less than 3 kg. Reserving 3 kg gives costs $1,1,0,0,21$ and a mean cost of $23/5=4.6$. A high shortage penalty can still select the median value in a small discrete sample.
2. Specify a fallback before testing, for example the training mean of 4 kg. Hold out entire future orders and include unseen identifiers in the evaluation. If every test identifier is new, the lookup table always uses its fallback and has the same test predictions as the constant baseline.
3. The validation average is $0.5(1)+0.5(4)=2.5$ kg. The target average is $0.8(1)+0.2(4)=1.6$ kg if the mean error within each family is stable. A new type of narrow-fabric order could violate this assumption.

## Further reading

James, Witten, Hastie and Tibshirani (2013), *An Introduction to Statistical Learning*, chapter 2, develops statistical learning and the assessment of prediction error. [Publisher's edition](https://doi.org/10.1007/978-1-4614-7138-7)
