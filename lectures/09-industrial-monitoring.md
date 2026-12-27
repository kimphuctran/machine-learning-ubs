# 9. When a process alarm could be a sensor fault

Two flowmeters feed a mixing vessel. The controller requests two units of A for every unit of B. Halfway through a shift the recorded ratio begins to creep upwards. A supervisor has several possibilities to consider. The feed valve may be sticking, the numerator probe may be drifting, or the measurements may still be varying within their expected range. What can be learned from the two readings, how long will the alarm take, and what additional observation would justify intervening?

## From industrial measurement to industrial AI

These questions have a documented history in Kim Phuc Tran's research. His doctoral work, defended at Nantes on 29 September 2016, studied ratios and compositional data in mixture processes. A paper with Philippe Castagliola and Giovanni Celano, published in June 2016, examined how measurement error changes the behaviour of a Shewhart ratio chart. Its examples included a real battery-recycling plant and a simulated food-production problem. The identity of the measurement, its physical interpretation and the reliability of the instrument all mattered before a chart could be interpreted. [Doctoral thesis](https://archive.bu.univ-nantes.fr/pollux/fichiers/download/f99d4bb6-59a8-4858-bf0b-19cd1a2001a4) · [Measurement-error study](https://doi.org/10.1080/00207543.2016.1198507)

Between December 2016 and November 2017, Tran worked at GIPSA-lab and Grenoble INP on automatic spectral monitoring and statistical classification for detecting and identifying onshore wind-turbine faults. A signal in a vibration spectrum raises a different question from the diagnosis of a particular mechanical fault. From December 2017 to August 2018, his LMBA–Université Bretagne Sud postdoctoral project addressed machine learning and computer vision for a smart factory. He taught *Python et machine learning* at UBS during the same period. The following two-flowmeter experiment is a teaching case developed for the 2026 edition. [Université de Lille HDR, pp. 16–17](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=21)

## Build a feature with a physical meaning

Let $A_t$ and $B_t$ be the true positive amounts delivered in batch $t$. Write $R_t=A_t/B_t$ and set $r_0=2$, the nominal ratio. A common change in throughput that multiplies both amounts by the same factor leaves their ratio unchanged. This feature therefore captures composition and discards total output. A second feature would be needed if total output also mattered.

For the synthetic experiment, assume a stable process with $\log R_t=\log r_0+U_t$, where $U_t$ is centred Gaussian with standard deviation $\sigma_U=0.012$. Instruments have multiplicative measurement errors. We write $A_t^*=A_t\exp(e_{A,t})$ and $B_t^*=B_t\exp(e_{B,t})$. The log errors have mean zero, standard deviations $s_A,s_B$ and correlation $\rho$. They are independent of $U_t$. Then the observed log-ratio deviation is exactly

$$
D_t=\log(A_t^*/B_t^*)-\log r_0=U_t+e_{A,t}-e_{B,t}.
$$

Independence of process fluctuations and instrument errors gives

$$
\sigma_D^2=\sigma_U^2+s_A^2+s_B^2-2\rho s_A s_B .
$$

This model is an illustrative positive-measurement model. The 2016 article studied a Shewhart-RZ chart under a linear covariate measurement-error model. Here we can calculate sensor effects exactly on the log scale. With independent probe errors of size $s_A=s_B=0.006$, the observed variance is $0.000216$, its standard deviation is $0.014697$, and one third of the variance comes from the measuring system. On the original scale, a persistent log shift of $0.014697$ multiplies the median ratio by $\exp(0.014697)\approx1.0148$. In these units, a shift of one observed standard deviation is about a 1.48% change.

## Translate an alarm into a stopping time

Let $Z_t=D_t/\sigma_D$. Observe batches in arrival order. A one-sided upper cumulative sum (CUSUM) keeps a short record of sustained positive deviations:

$$
C_0=0,\qquad C_t=\max(0,C_{t-1}+Z_t-k),\qquad
T=\inf\{t\geq1:C_t\geq h\}.
$$

The reference value $k$ is the allowance removed at every batch. The decision limit $h$ defines the first signal. In this example $k=0.5$. For a Gaussian model with unit variance, the log likelihood ratio comparing a mean of $1$ with a mean of $0$ at observation $z$ is $z-1/2$. Accumulation therefore has a direct interpretation as evidence for a sustained positive shift of one standard deviation. Resetting at zero allows a new sequence of positive evidence to begin without carrying a long negative history forward.

For a hand calculation set $h=2$ and let $Z_t$ take the successive values $1.2,-1.0,1.4,1.1,1.3$. The five values of $C_t$ are $0.7,0,0.9,1.5,2.3$. The chart signals at the fifth batch. A separate lower chart would be needed if a decreasing ratio also required action. The laboratory simulation below uses higher limits than this short hand calculation.

## A finite observation window

In statistical process monitoring, the in-control average run length is $E_0[T]$, the expected number of batches until the first false signal under stable operation. A team that runs for $H$ batches can also ask for $P_0(T\le H)$, the chance of at least one false signal during its campaign. Overlapping CUSUM evidence makes sequential exceedances dependent, even when the underlying observations are independent.

Run `python labs/05_process_monitoring.py` from the repository root. The program generates 6,000 independent trajectories of 250 batches, with independent Gaussian fluctuations over time. Within each trajectory, the same base draws are reused across design choices. This pairs the comparisons. The baseline centre and scale are specified by the generator. In a plant they would have to be estimated from a qualified reference period, after checking changes in recipes, sensors, shifts and serial dependence.

| Scenario | Signal by 25 | Signal by 250 | Unsignalled at 250 | Mean batches observed |
|---|---:|---:|---:|---:|
| Stable process, $h=4$ | 0.063 | 0.534 | 2,796 | 176.98 |
| Stable process, $h=5$ | 0.022 | 0.240 | 4,560 | 219.14 |
| Stable, $h=5$, standardised by $\sigma_U$ only | 0.101 | 0.727 | 1,639 | 142.88 |
| Shift in true log ratio, $h=5$ | 0.979 | 1.000 | 0 | 10.35 |
| Equal upward bias in numerator probe, $h=5$ | 0.979 | 1.000 | 0 | 10.35 |

The last column estimates $E[\min(T,250)]$. A trajectory without an observed alarm contributes 250 fully observed batches. Its eventual run length remains unknown. Restricting the average to trajectories that signalled would overrepresent short runs. At $h=5$, the 95% Wilson interval for the simulated stable-process probability of a signal by batch 250 is $[0.2294,0.2510]$. This interval quantifies Monte Carlo sampling uncertainty under the chosen model. Instrument ageing and a changed operating regime require new evidence.

The third row uses the same $D_t$ as the second row but divides it by $0.012$. Standardised fluctuations are too large, and the estimated chance of a false signal by batch 250 rises from 0.240 to 0.727. A team can change the alarm rate dramatically without any physical deterioration simply by using the wrong measurement model.

## Where the signal stops and diagnosis begins

In the last two rows the shift begins at the first batch with $C_0=0$. One scenario moves $U_t$ upwards by $\sigma_D$. The other adds the same constant to the numerator probe's log error. Both produce the identical sequence of observed deviations for every paired run. Any diagnostic classifier using only that sequence faces the same ambiguity. High detection probability establishes sensitivity to the symptom. Diagnosing the cause requires another source of information.

A practical investigation could remeasure a flagged batch using an independently calibrated instrument, examine the individual flow readings, and check recent valve and instrument work. Record the measurement units, the time the alarm fired, the chart settings and the operator's disposition. If review is required before changing a setpoint, that review must be part of the decision procedure being evaluated. The distinction between signal, evidence and authority gives the subsequent HCLM discussion a concrete industrial starting point.

## Exercises

1. Suppose the two probes have the same log-error standard deviation of 0.006 but correlation $\rho=0.5$. Compute $\sigma_D$ and the proportion of the observed variance attributable to the measurement system. What kind of instrument error would cancel exactly?
2. At $h=5$, use the stable-process row to calculate the number of paths that had a first false signal by batch 250. What would be wrong with reporting 219.14 as an empirical estimate of the unrestricted in-control ARL?
3. A technician suggests estimating the cause of the last-row alarm by enlarging the neural network trained solely on log-ratio histories. What observation could distinguish the two hypotheses? What performance quantity would be relevant if the shift began late in a running campaign?

## Worked answers

1. The error variance is $2(0.006)^2-2(0.5)(0.006)^2=0.000036$. Together with process variance $0.000144$, the observed variance is $0.000180$, giving $\sigma_D\approx0.01342$. Measurement contributes 20%. An exactly shared additive log error, such as a common multiplicative gain applied to both amounts, cancels in the log difference.
2. There were $6000-4560=1440$ signals, or 24%. The eventual alarm times of the other 4,560 paths exceed 250 and are unknown. Their contribution is capped at 250 in the displayed mean. One could extend the simulation until signals occur or evaluate the unrestricted expectation with a separately justified stopping-time model.
3. Identical conditional laws for the observed feature supply no information that separates the two causes. An independently measured numerator and denominator, taken at the flagged operating point, can test whether the original ratio differs from an independent estimate subject to known uncertainty. For a shift beginning at batch $\tau$, report a detection-delay measure such as $E[T-\tau+1\mid T\ge\tau]$ under a specified shift and initialization, alongside the probability of a false signal before $\tau$. The shift-from-start experiment answers a different timing question.
