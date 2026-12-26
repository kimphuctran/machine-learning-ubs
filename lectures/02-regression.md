# 2. Linear regression, shrinkage and gradient descent

Suppose a technician wants to predict drying time from a machine's temperature offset relative to its nominal setting. A fitted line gives a prediction and a slope with physical units. Before interpreting the slope, examine how it was estimated, how far the machine settings varied and how the coefficient responds to a small change in the data.

## Least squares as a projection

For observations $(x_i,y_i)$ with $p$ features, predict $\hat y_i=b+x_i^\top w$. Ordinary least squares chooses the intercept $b$ and slopes $w$ to minimize the sum of squared residuals. For a fixed $w$, differentiating with respect to the intercept gives $b=\bar y-\bar x^\top w$. Center the training inputs and outputs, writing $X_c$ for the centered design and $y_c$ for the centered responses. The stationarity condition becomes

$$
X_c^\top (y_c-X_cw)=0.
$$

At the solution the residual is perpendicular to every centered feature column. With full column rank, the coefficients are unique. Nearly redundant features can give similar predictions while producing unstable coefficients. Use a least-squares solver based on QR or singular value decomposition in numerical work. A slope measures an adjusted linear association on the observed settings. A causal response to increasing machine temperature would need a defensible intervention design.

## Ridge regression and feature units

Ridge regression adds a quadratic penalty to the slopes. Use the following convention throughout this chapter, with $n$ training rows and an unpenalized intercept.

$$
J(w)=\frac{1}{2n}\lVert y_c-X_cw\rVert_2^2+\frac{\lambda}{2}\lVert w\rVert_2^2,\qquad \lambda\ge 0.
$$

Setting the gradient to zero yields a linear system.

$$
(X_c^\top X_c+n\lambda I)\hat w=X_c^\top y_c.
$$

If $\lambda>0$, the left-hand matrix is positive definite even when columns are redundant. Along a principal direction with singular value $s>0$, ridge multiplies the ordinary least-squares coefficient in that direction by $s^2/(s^2+n\lambda)$. Weakly supported directions shrink most. Choose the penalty by validation. If software minimizes the **sum** of squared residuals plus $\alpha\lVert w\rVert^2$, its parameter satisfies $\alpha=n\lambda$ under the same preprocessing.

Changing kilograms to grams divides the corresponding slope by 1,000 for equivalent predictions and changes its penalty. Standardizing predictors using training-set means and scales gives a common scale for shrinkage. Preserve those training transformations when predicting. A predictor with zero training variance has no slope information and can be dropped.

## A three-setting experiment

Take the temperature offsets $x=(-1,0,1)$ °C and observed times $y=(1,2,6)$ minutes in an illustrative trial. Here $\bar x=0$, $\bar y=3$, $\sum x_i^2=2$, and $\sum x_i(y_i-3)=5$. Ordinary least squares gives $\hat w=5/2$ and $\hat b=3$. The fitted times are 0.5, 3 and 5.5 minutes. The residual sum of squares is $0.25+1+0.25=1.5$.

For $\lambda=2/3$, the ridge slope is $5/(2+3\lambda)=1.25$. The intercept stays at 3. Predictions at the extreme offsets move toward the mean, to 1.75 and 4.25. The larger training residual sum of squares, 4.625, is the price of shrinkage on this sample. Its effect on future prediction error needs held-out measurements.

![Three drying-time observations with the least-squares line and a flatter ridge line.](../figures/ridge-drying-time.png)

*Both lines pass through 3 minutes at the mean temperature offset. Shrinkage halves the slope in this experiment.*

## Computing the same answer iteratively

Full-batch gradient descent starts at a chosen vector $w_0$ and updates it with learning rate $\eta$.

$$
w_{t+1}=w_t-\eta\left[\frac{1}{n}X_c^\top(X_cw_t-y_c)+\lambda w_t\right].
$$

For a positive definite quadratic with Hessian $H=X_c^\top X_c/n+\lambda I$, a constant step with $0<\eta<2/\lambda_{\max}(H)$ converges. Units can influence how quickly different directions converge. Standardization often improves that conditioning. In the numerical example the ridge gradient is $(4/3)w-5/3$. With $w_0=0$ and $\eta=1/2$, the first iterate is $5/6$. Each step multiplies the distance to the optimum by $1/3$. A numerical implementation can check its answer against the direct linear solve and the norm of the final gradient.

## Exercises

1. For the three-setting example, compute the prediction at offset $0.5$ °C from each fitted line. Which line would you deploy from these predictions alone?
2. Suppose two centered feature columns are identical. Show what ordinary least squares learns about the two slopes and how a positive ridge penalty distributes their combined slope.
3. What happens to the ridge iterates in the worked example at a learning rate of $1.5$? What is the corresponding penalty for a solver that uses unnormalized residual sum of squares?

## Worked answers

1. The least-squares prediction is $3+2.5(0.5)=4.25$ minutes. Ridge gives $3+1.25(0.5)=3.625$ minutes. Compare their errors on held-out settings relevant to deployment. A small experiment covering only three offsets gives little basis for extrapolation.
2. Writing the shared column as $z$, its contribution is $z(w_1+w_2)$. The fit can identify a combined slope when $z$ varies, and all pairs with that sum have the same residuals. For fixed sum $s$, the quadratic penalty $w_1^2+(s-w_1)^2$ is minimized at $w_1=w_2=s/2$. Ridge also shrinks the optimized sum itself.
3. The error multiplier becomes $1-1.5(4/3)=-1$. Unless initialized exactly at the optimum, the iterates alternate between two values. In the unnormalized convention the penalty is $\alpha=n\lambda=2$.

## Further reading

Hastie, Tibshirani and Friedman (2009), *The Elements of Statistical Learning*, chapter 3, covers linear methods for regression, including ridge regression and the geometry of shrinkage. [Publisher's edition](https://doi.org/10.1007/978-0-387-84858-7)
