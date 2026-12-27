# 10. From improving a model to authorizing an industrial decision

A mill has a working inspection policy. A proposed threshold would send more rolls to an inspector. Its average cost is lower in the historical replay. The quality engineer asks two further questions. Which rolls would lose a correct decision under the change? How much independent production experience supports adoption? These questions connect the course’s original subjects of prediction, measurement and decision-making to Kim Phuc Tran’s later Human-Centered Learning Mechanics (HCLM) research. The examples below are additions to the 2026 edition.

## When a change in representation reaches the decision

Consider a machine with two standardized inputs, vibration $x$ and an auxiliary signal $u$. A toy encoder stores $(ax,bu)$, but its deployed readout predicts the continuous score $f_{a,b}(x,u)=ax$. For this thought experiment $u$ has variance one. The second encoded coordinate has variance $b^2$. Moving $b$ from 1 to 0.5 reduces that variance by 75%. At fixed $a$, every predicted score, inspection decision and measured prediction loss stays the same. A change to an internal summary can be large while its observable effect on this decision is zero.

Write $q(\theta)$ for the vector of scores on a declared set of probe inputs, with parameters $\theta$. For a small update direction $v$ and step size $\eta$, the predicted score change to first order is $\eta J_q(\theta)v$, where $J_q$ is the Jacobian of the probes. In the toy readout its two columns are the observed $x$ values and a column of zeros. The direction $(0,1)$ is invisible to every probe. Even a change visible in scores may leave all thresholded decisions unchanged. Probes that omit a rare fabric construction can also leave its responses unmeasured.

Tran’s HCLM preprint makes this distinction operational in learning. A task loss, an information functional and protected risks have different roles. Experts specify which outcomes must be preserved, what changes are permitted and who may authorize an update. A local direction that looks promising must also pass tests at the actual step size. The paper derives conditions for feasible updates and reports experiments in which extra compression worsens held-out loss. The variance example above isolates observability; the paper develops a noise-calibrated covariance information functional and a more general projective geometry. [HCLM preprint, v4, 22 December 2026](https://arxiv.org/abs/2605.22940v4)

In the public two-parameter lab, take seven steps using the Balanced setting and authorization enabled. Six steps are accepted. At attempt seven, protected risk is about 0.1438 against a limit of 0.24. Yet the fastest feasible local decrease of the information functional is about 0.01275 and the request is 0.05. The controller holds. Set the information request to 0.01 and repeat from the reset state. The seventh attempt now passes. Pausing authorization blocks a mathematically feasible update. These values come from the lab’s specified objective and constraints. An industrial team must define its own probes, tolerances and authority. [HCLM interactive lab](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/#lab) · [Controller implementation](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/blob/5980e4a4dc3bdc3ee44368b0ba8b7ae116645d72/hclm.py)

## Compare the same rolls under both policies

The textile capstone provides a simpler setting for studying a release decision. It keeps the predictor fixed and changes only its threshold. An inspection on a sound roll costs 1 unit and a missed defect costs 8. The first 36 lots fit the model. The next 12 select the incumbent threshold, 0.17, by minimizing validation cost. The proposed threshold is fixed by the stipulated costs: inspect at $p\ge 1/9$ if estimated probabilities are calibrated. Both policies then face the same final 12 lots. The program performs this chronological replay on the existing synthetic data. An instructor rerunning it is reproducing a known example; a new release claim would require a separately reserved audit.

Let $I$ and $C$ denote the incumbent and candidate actions, encoded as 1 for inspect and 0 for pass. Let $Y$ be the later reference label from full examination, with 1 for a defective roll. Define two joint probabilities over the target roll population.

$$
h=P(I=Y,\ C\ne Y),\qquad g=P(I\ne Y,\ C=Y).
$$

The first is the fraction of all rolls that would lose a previously correct decision, often called a negative flip. The second is the fraction corrected. The unweighted error-rate difference is $h-g$. The conditional fraction of incumbent successes lost is $h/P(I=Y)$ when the denominator is positive. Specify the denominator before choosing a limit. For binary actions, every disagreement contributes to exactly one of the two flip counts if the reference label is known.

| Outcome on the same audit roll | Candidate correct | Candidate wrong | Total |
|---|---:|---:|---:|
| Incumbent correct | 171 | 49 | 220 |
| Incumbent wrong | 9 | 131 | 140 |
| Total | 180 | 180 | 360 |

By lowering its threshold the candidate inspects 58 additional rolls. Forty-nine are sound and nine are defective. The candidate makes 40 more unweighted errors than the incumbent, yet saves $8\times9-49=23$ cost units. Cost per roll falls from $238/360=0.661$ to $215/360=0.597$. Lower cost, loss of prior correct decisions and additional workload can coexist. Each should have its own entry in an inspection report. Where an inspector cannot handle 58 additional rolls, the proposed policy also faces a capacity constraint.

## How much independent evidence supports the change?

For this exercise declare three conditions for adoption: the observed mean cost must decrease, an upper bound on the joint lost-correct fraction must be at most 0.15, and a reviewer must authorize the change. The 15% limit and one-sided 5% error allowance are teaching choices. The first condition is a descriptive target on this replay. A team seeking a statistical claim for the cost gain would also need a suitable paired cost analysis.

The 360 labels measure this file exactly. Future lots present a different question. Let $H_j$ be the fraction of lost-correct decisions in audit lot $j$. Each $H_j$ lies in $[0,1]$. If the $m$ lot fractions are independent, a one-sided Hoeffding upper bound for the average of their expectations, at confidence $1-\delta$, is

$$
U=\min\!\left\{1,\ \overline H+
\sqrt{\frac{\log(1/\delta)}{2m}}\right\}.
$$

The inequality permits dependence among the rolls of each lot. With 30 rolls in each lot, the equal-lot mean equals the pooled roll fraction. Lot 50 loses nine correct decisions out of 30 without a single correction. Lot 57 loses two and gains three. Across all lots the estimate is $49/360=0.136$, while $U=0.489$ at $m=12$, $\delta=0.05$. The observed fraction is inside the chosen tolerance and the evidence bound crosses it. Thus the rule returns **hold**, including when authorization is enabled. The bound is conservative and does not establish that the true harm exceeds the limit. [Hoeffding’s inequality for bounded independent variables](https://doi.org/10.1080/01621459.1963.10500830)

Independence of successive lots and relevance to future production must be justified separately. Tension drifts in the generator. Even if audit lots are independent, the bound concerns their average expected harm and cannot transfer itself to a new product mix. For unequal lot sizes, a typical lot and a typical roll are distinct estimands. Repeated threshold searches or repeated looks at the same outcomes require a design that accounts for selection. Identify the next unexamined time window before revising a release claim. Run `python labs/06_policy_audit.py` from the repository root, and add `--authorize` to simulate the reviewer’s decision.

## Research cases for the workshop

**Replacing a reference procedure.** TEX-KNOW studies the recovery of an archived fabric-weight category from knitting records. It holds a candidate fixed at 403 errors on 4,300 August records. Previously correct decisions lost by the candidate rise from 40 to 209 when the reference is recomputed under an access requirement. With a count limit of 86 records (2% of this file), the two reference definitions lead to different verdicts. The unit is a specification record. A wrong recovered category cannot be equated to a physically defective roll. For a mill’s own audit, state which historic workflow was actually available and how missing measurements were acquired. [TEX-KNOW paired comparison](https://github.com/kimphuctran/TEX-KNOW/blob/e865a6336c6fdd3ba6022fd51e1f57bad38ad3b0/study/results/reference_strata.csv)

**Choosing what information to retain.** On the same textile records, a controlled extra-trees comparison fixes the July fitting labels and the decoder settings. Raw source fields yield 366 August errors, scores plus class winners from the earlier models yield 269, and class winners alone yield 494. The intermediate sources differ in what a later decision-maker can observe. The comparison is exploratory on this archive. A new production window is needed to confirm a policy chosen with these results. [TEX-KNOW controlled results](https://github.com/kimphuctran/TEX-KNOW/blob/4668bad90a683fbe7b3ea9e750fd571fd32fcdaa/study/controls/results/fitted.csv)

**Protecting several diagnostic procedures.** MIPST-KNOW asks which tests a team should buy, in what order, before it replaces several existing procedures. The overlap of correct and incorrect decisions changes how much each procedure stands to lose. In the classroom, make students register a loss limit for each incumbent and an information budget along each test path. If a single raw error rate were all that had been retained from each old system, some of the necessary overlaps would be unknown. [MIPST-KNOW project and replication material](https://github.com/kimphuctran/MIPST-KNOW/tree/4ff446ef853c758c5053aa2ec01a5472c4a4edce)

These cases distinguish three engineering levels. The original sensor measurements support a prediction. A threshold turns the prediction into an inspect-or-pass decision. A separate authority evaluates whether the proposed operating rule should replace the incumbent. HCLM also studies the **learning update itself**; the paired inspection audit in this chapter operates downstream of training and does not run HCLM’s optimizer.

## Exercises

1. A vibration score $ax$ has been fitted on one line. The probe set contains only $x=0$. Derive $J_q$ and give a parameter change that is invisible on these probes but changes predictions in production.
2. Recover the four cells of the paired table from the two incumbent correctness totals and the 49 losses and 9 corrections. Calculate the joint harm, conditional harm and the change in ordinary classification error. Which denominator belongs in the declared release rule?
3. Two existing pump procedures each misdiagnose ten of the same hundred pumps, but only their marginal counts are known. If the second replaces the first, construct the smallest and largest possible joint harm. Identify the extra information needed to decide whether a 5% limit is satisfied.

## Worked answers

1. Each row of the probe Jacobian is $(x,0)=(0,0)$. Increasing $a$ by 0.2 changes every score by $0.2x$. All monitored scores remain zero, while a production case at $x=3$ moves by 0.6. A probe set spanning the working range, with deliberate coverage of rare settings, can detect this change. Coverage remains a property of the specified probes and intended population.
2. Among the 220 incumbent successes, 171 stay correct and 49 become wrong. Among the 140 incumbent errors, 9 become correct and 131 stay wrong. Joint harm is $49/360=13.61\%$, conditional harm is $49/220=22.27\%$, and unweighted error rises by $(49-9)/360=11.11$ percentage points. The teaching rule uses joint harm over all rolls, estimated from independent production units for its uncertainty calculation.
3. If both procedures miss exactly pumps 1–10, no incumbent success is lost. If the first misses pumps 1–10 and the second misses pumps 11–20, ten incumbent successes are lost, giving 10% joint harm. Marginal accuracy is 90% in both constructions. Match both decisions and the reference labels on the same representative pumps, or obtain other evidence constraining the overlap. In a finite audit, describe the population and quantify sampling uncertainty before authorizing a replacement.
