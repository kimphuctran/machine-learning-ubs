# 3. From class probabilities to inspection decisions

A line camera measures the texture of a manufactured panel. The system can pass the panel or send it to an inspector. A predicted defect probability and a routing decision answer two separate questions. The first is a statement about uncertainty. The second requires a choice about error costs and may depend on the inspection capacity for that shift.

## Logistic regression

Let $Y=1$ indicate a defect. Logistic regression models the conditional probability of a defect through a linear predictor in the log odds.

$$
z=b+w^\top x, \qquad p(x)=\frac{1}{1+\exp(-z)}, \qquad \log\frac{p(x)}{1-p(x)}=z.
$$

A one-unit increase in $x_j$, holding other features fixed, multiplies the modelled odds by $\exp(w_j)$. The change in probability depends on the starting probability. For a continuous predictor the local slope is $w_jp(1-p)$, so an identical log-odds change has a smaller probability effect near 0 or 1.

For independent binary responses conditional on the feature rows, the likelihood is the product of $p_i^{y_i}(1-p_i)^{1-y_i}$. Taking the negative logarithm turns the product into a sum. Dividing by the number of cases yields the average log loss.

$$
J(b,w)=-\frac{1}{n}\sum_{i=1}^{n}\big[y_i\log p_i+(1-y_i)\log(1-p_i)\big].
$$

For a single row, the derivative with respect to its score $z_i$ is $p_i-y_i$. A badly missed positive case therefore pushes its score upward on a gradient step. A numerically stable implementation computes each loss as $\max(z_i,0)+\log(1+\exp(-|z_i|))-y_iz_i$. A quadratic penalty on $w$ controls large coefficients, especially when the classes are perfectly separated in training and the unpenalized likelihood can keep improving as coefficients grow.

## Deriving the Bayes action

Suppose a good panel sent to inspection incurs loss $C_{FP}$, a defective panel passed incurs loss $C_{FN}$ and both correct decisions have zero loss. For a panel with defect probability $p$, the two conditional expected losses are

$$
r(\mathrm{inspect}\mid x)=C_{FP}(1-p), \qquad r(\mathrm{pass}\mid x)=C_{FN}p.
$$

When the costs are positive, inspect if $p\ge C_{FP}/(C_{FP}+C_{FN})$. Either action is optimal at equality. A threshold of 0.5 corresponds to equal costs. If every inspection incurs a fee, including inspections of defective panels, write down the four actual losses and compare the two expected losses again. A numerical threshold obtained from the simpler table can then change.

The rule assumes a probability appropriate for the population where it will be used. To assess calibration, compare predicted and observed frequencies on held-out examples. Among panels assigned risks around 0.2, roughly one in five should be defective if the probability estimates are calibrated in that range. Examine the number of observations in each range. Changing the mix of products or oversampling defects during training can change the interpretation of a fitted probability.

## A panel on the decision boundary

Use an illustrative fitted model with one standardized texture measurement $x$, intercept $-3$ and slope $0.8$. A panel with $x=1.5$ receives $z=-1.8$ and $p=1/(1+e^{1.8})\approx 0.142$. Take $C_{FP}=1$ and $C_{FN}=9$. Then the cutoff is $0.1$.

| Action | Conditional expected loss |
| --- | ---: |
| Inspect | $1(1-0.142)=0.858$ |
| Pass | $9(0.142)=1.278$ |

Send the panel for inspection. Its most probable class is still “good”. The cost of the less probable error explains the action. The cutoff on the original standardized feature is $x=(\log(0.1/0.9)+3)/0.8\approx1.0035$. A panel exactly one standard deviation above the feature mean falls just below the cutoff. Keep full precision in the decision code, especially near such boundaries.

## What should be evaluated?

Use log loss or Brier score to assess probabilities and a confusion matrix at the chosen threshold to assess routing. Class weights used during fitting change the optimized loss. Checking calibration on a naturally sampled development set is important when those weights differ across classes. If the threshold is estimated by searching for the lowest observed cost, keep that search inside the training or validation procedure. Evaluate the selected threshold once on the final test sample.

## Exercises

1. A panel received an estimated defect probability of 0.8. Compute its individual log loss if it is defective and if it is good. Use natural logarithms.
2. Suppose every inspection costs 1 unit and prevents all losses due to defects, while passing a defective panel costs 9 units. Derive the new inspection threshold.
3. Two equally sized groups receive probabilities 0.1 and 0.7. Observed defect rates are 0.2 and 0.6 respectively. What does the overall average conceal?

## Worked answers

1. For a defect the loss is $-\log(0.8)\approx0.223$. For a good panel it is $-\log(0.2)\approx1.609$. Confident mistakes receive a larger penalty.
2. The expected loss of inspection is always 1. The expected loss of passing is $9p$. Inspection is optimal when $p\ge1/9\approx0.111$, with either action allowed at equality. Here the inspector also incurs the fee on true positives.
3. The average predicted probability and average observed rate are both 0.4. The lower-risk group is underpredicted by 0.1, while the higher-risk group is overpredicted by 0.1. Compare group sizes and uncertainty before concluding that these discrepancies persist in the next sample.

## Further reading

James, Witten, Hastie and Tibshirani (2013), *An Introduction to Statistical Learning*, chapter 4, covers classification, logistic regression and discriminant analysis. [Publisher's edition](https://doi.org/10.1007/978-1-4614-7138-7)
