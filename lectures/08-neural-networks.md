# 8. Neural networks and backpropagation

Suppose a production line has two signals, one for load and one for vibration. A fault may become likely only after a combination of the two exceeds a threshold. A hidden unit can learn that weighted threshold from examples. Several hidden units give the model several thresholds, whose outputs can be combined into a prediction.

## A network as a composition

For an input column vector $x\in\mathbb R^p$ and a hidden layer of width $d$, define

$$
z=Wx+b,\qquad h_j=\max(0,z_j),\qquad a=v^\top h+c,\qquad
\hat p=\frac{1}{1+\exp(-a)} .
$$

The hidden weight matrix $W$ has shape $d\times p$. The vectors $b$ and $v$ have length $d$, and $c$ is a scalar. Each rectified linear unit (ReLU) passes through positive preactivation and sets negative preactivation to zero. The logit $a$ is therefore piecewise affine in the inputs. If the hidden activation were the identity at every unit, substituting $h=Wx+b$ would collapse this composition into a single affine logit.

For a binary label $y\in\{0,1\}$, minimise the average binary cross-entropy over training observations. For one observation,

$$
\ell=-y\log\hat p-(1-y)\log(1-\hat p)
    =\log(1+\exp(a))-ya .
$$

The second expression can be evaluated stably as $\max(a,0)-ya+\log(1+\exp(-|a|))$. Working from logits avoids taking the logarithm of a probability rounded to zero.

## Passing derivatives backwards

Differentiating the loss with respect to the output logit yields $\delta_a=\hat p-y$. Apply the chain rule from the output back to the hidden layer, with all weights held at their forward-pass values,

$$
\frac{\partial\ell}{\partial v}=\delta_a h,\qquad
\frac{\partial\ell}{\partial c}=\delta_a,\qquad
\delta_z=(v\delta_a)\odot\mathbf{1}_{z>0}.
$$

The symbol $\odot$ denotes componentwise multiplication. Choosing a derivative of zero at a ReLU's kink gives a definite computational convention. Finally,

$$
\frac{\partial\ell}{\partial W}=\delta_z x^\top,\qquad
\frac{\partial\ell}{\partial b}=\delta_z .
$$

The outer product already has the required $d\times p$ shape. Accumulate and average the gradients over a mini-batch, add the gradient of any regularisation term and then update the parameters together. Updating the output weights early would use an inconsistent value of $v$ in $\delta_z$.

## Worked example: one labelled observation

Take two standardised signals $x=(1,2)^\top$ and a confirmed fault $y=1$. Use one hidden unit with $w=(0.4,-0.1)^\top$, $b=0.3$, output weight $v=-0.8$ and output bias $c=0.4$.

1. The hidden preactivation is $0.4-0.2+0.3=0.5$, so $h=0.5$. The output logit is $-0.8(0.5)+0.4=0$. Consequently $\hat p=0.5$ and $\ell=\log 2\approx0.6931$.
2. The output derivative is $-0.5$. The gradients for $v$ and $c$ are $-0.25$ and $-0.5$. The hidden derivative is $(-0.8)(-0.5)=0.4$, giving gradients $(0.4,0.8)^\top$ for $w$ and $0.4$ for $b$.
3. With ordinary gradient descent, learning rate 0.1 and no penalty, the updated values are $w=(0.36,-0.18)^\top$, $b=0.26$, $v=-0.775$ and $c=0.45$. A second forward pass gives $h=0.26$ and $a=0.2485$. The updated probability is approximately 0.562 and the loss on this observation has decreased.

The positive-class probability went up while the hidden activation went down. The downstream weight was negative, so a smaller activation removed part of a negative contribution. Interpreting a single hidden value in isolation would miss this sign.

## Training a model that generalises

A mini-batch update replaces the full training gradient by an estimate from a subset of observations. Shuffling within a training set and initialising units differently can help optimisation. Keep a chronological or group-aware validation split where the intended use requires one. Standardise inputs using the training partition. Use a simple linear classifier on the same features and split to measure what the hidden layer contributes.

A common penalty is $\lambda(\lVert W\rVert_F^2+\lVert v\rVert_2^2)/2$. Its gradients add $\lambda W$ and $\lambda v$ to the corresponding data gradients. Early stopping selects an epoch using a validation metric. Keep the parameters from the selected epoch and reserve independent test observations for the final estimate. Training loss that falls while validation loss rises suggests overfitting. Loss that diverges in both sets can indicate a step size or scaling problem.

Network width, regularisation and the number of epochs affect the fitted function jointly. Record the seed, split, learning-rate schedule and stopping criterion so that another learner can reproduce the comparison. A probability returned by a sigmoid still requires a calibration check if it will determine costly actions.

## An update the monitored probes cannot see

Backpropagation computes a direction in parameter space. A validation system sees only the outputs it records. If a probe records a single score $q(\theta)=\theta_1+\theta_2$, a proposed change $(0.1,-0.1)$ leaves that score unchanged, whereas the output $r(\theta)=\theta_1-\theta_2$ rises by 0.2. A flat trace on $q$ therefore supplies no evidence that $r$ stayed stable. For an inspection network, a probe set that omits glossy or fast-moving material can create a related gap in coverage. Unit 10 examines how HCLM formalises observability and protected risks, and how a downstream decision can use independent review. [Governed updates](10-governed-updates.md)

## Exercises

1. Keep the original weights in the worked example but change the hidden bias to $-1$. Which parameters receive a nonzero data gradient on this example?
2. Return to the original worked example. Add an $\ell_2$ penalty with $\lambda=0.2$ on the weights only. Compute the penalised gradient for $v$ and for the first input weight.
3. A model's training loss falls over four epochs. Its validation losses are 0.56, 0.48, 0.46 and 0.49. If this list covers all candidate checkpoints and smaller loss is preferred, which checkpoint is selected? Which performance estimate should be reported for it?

## Worked answers

1. The preactivation becomes $0.4-0.2-1=-0.8$. The hidden activation is zero, so the data gradient of $v$ is zero and the hidden gate blocks the gradients of $w$ and $b$. Only $c$ changes, with gradient $\sigma(0.4)-1\approx-0.4013$.
2. The data gradient of $v$ is $-0.25$; adding $0.2(-0.8)$ gives $-0.41$. The first input weight has data gradient $0.4$; adding $0.2(0.4)$ gives $0.48$.
3. Select the epoch-three parameters. The value 0.46 helped choose that checkpoint. Report the chosen model's loss on a separate test set drawn according to the deployment design. Repeated seed runs can illustrate training variability.

## Further reading

- I. Goodfellow, Y. Bengio and A. Courville (2016), *Deep Learning*, chapter 6, “Deep Feedforward Networks.” [Chapter](https://www.deeplearningbook.org/contents/mlp.html)
- I. Goodfellow, Y. Bengio and A. Courville (2016), *Deep Learning*, chapter 7, “Regularization for Deep Learning.” [Chapter](https://www.deeplearningbook.org/contents/regularization.html)
