# Python et machine learning

**Kim Phuc Tran · Université Bretagne Sud (UBS), France · Licence 3 · 24 h TD**

Between 2014 and 2018, before joining ENSAIT, Kim Phuc Tran edited and completed the wider collection of teaching materials. Within that period he prepared and taught this UBS course in **2017–2018**. In December 2026 he gave the material a final edit, updated selected examples and Python practicals to reflect current knowledge, and released it publicly. The edition includes the English coursebook, French classroom slides and a textile inspection project. [Teaching and editorial history](HISTORY.md)

Kim Phuc Tran’s teaching appointment at UBS ran from December 2017 to August 2018. These tutorials formed part of the teaching he had developed since 2009, beginning with engineering mathematics and automatic control in Vietnam. He joined ENSAIT in September 2018. [Teaching record, §1.2.1 (PDF)](https://hal.science/tel-05637341v1/document#page=23)

| Course material | Read online | Download |
|---|---|---|
| English coursebook, 60 pages | [Read the coursebook](https://cdn.jsdelivr.net/gh/kimphuctran/machine-learning-ubs@382225f52e386709d85d390bf407e257af7ce635/edition/Machine_Learning_UBS.pdf) | [Download the English PDF](https://github.com/kimphuctran/machine-learning-ubs/raw/382225f52e386709d85d390bf407e257af7ce635/edition/Machine_Learning_UBS.pdf) |
| Diaporama en français, 34 pages | [Lire le diaporama](https://cdn.jsdelivr.net/gh/kimphuctran/machine-learning-ubs@382225f52e386709d85d390bf407e257af7ce635/slides/Diaporama_FR.pdf) | [Télécharger le PDF français](https://github.com/kimphuctran/machine-learning-ubs/raw/382225f52e386709d85d390bf407e257af7ce635/slides/Diaporama_FR.pdf) |

[Teaching website](https://sites.google.com/view/kim-phuc-tran/home#h.rjfznvlrya9m_l) · [Lecture notes on GitHub](lectures/00-python.md) · [Python practicals](labs/README.md) · [Français](guide/FR.md) · [Nederlands](guide/NL.md) · [Tiếng Việt](guide/VI.md)

## Industrial AI before 2018

Two published results and a research appointment anchor the course. In 2016, Tran and colleagues examined how measurement error affects a quality-ratio chart, including a battery-recycling application. From December 2016 to November 2017 at GIPSA-lab/Grenoble INP, he worked on spectral monitoring and statistical classification for wind-turbine fault detection. A 2017 paper on one-class SVMs in wireless sensor networks addressed anomaly detection when fault labels are scarce. At UBS, the Python tutorials coincided with a smart-factory machine-learning and computer-vision project. [Research and teaching record](HISTORY.md) · [Ratio monitoring](https://doi.org/10.1080/00207543.2016.1198507) · [Sensor-network paper](https://doi.org/10.1109/ATC.2017.8167642)

The expanded edition follows the engineering question through measurement, detection and authority to act. It connects the pre-2018 work to the manufacturing volume first published in 2021, then to the 2026 HCLM programme and its related experiments. [Course perspective and sources](edition/perspective.md)

| Study | What the student can test |
|---|---|
| [Sensor error and sequential monitoring](lectures/09-industrial-monitoring.md) | Run the same stable production paths through two normalisations and count first false alarms within 250 batches. |
| [Rotating-machine diagnosis](cases/vibration.md) | Explain why a detector sees a spectral line at nominal speed and loses it on a faster machine. |
| [HCLM and inspection-policy updates](lectures/10-governed-updates.md) | Pair decisions before and after a proposed update, estimate lost incumbent successes by lot, and determine whether release is justified. |

The research exercises use the [HCLM controller](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE), [TEX-KNOW](https://github.com/kimphuctran/TEX-KNOW) and [MIPST-KNOW](https://github.com/kimphuctran/MIPST-KNOW) to compare three decisions: whether to accept a learning update, how much information an inspection needs, and how to protect several incumbent procedures. The companion courses supply the mathematics, feedback control and instrumentation background. [Engineering Mathematics](https://github.com/kimphuctran/engineering-mathematics) · [Automatic Control Theory](https://github.com/kimphuctran/automatic-control-theory) · [Industrial Automatic Control Devices](https://github.com/kimphuctran/industrial-automatic-control-devices)

## What students will learn

Starting with a few measurements from a coating line, students build a predictor they can check by hand. They then use Python to compare competing models on unseen specimens, explain how scaling or regularisation changes an answer, and decide when a probability warrants an inspection. The final project asks for an operational decision under unequal costs and a chronological split by production lot.

Students should be familiar with functions, vectors, means and simple probabilities. The opening unit introduces the Python and NumPy conventions used in the rest of the course.

## Lecture notes

| Unit | Topic | Question for class |
|---|---|---|
| 0 | [Python, NumPy and a first predictor](lectures/00-python.md) | What does one row describe, and what would an array of the wrong shape compare? |
| 1 | [Formulating a learning problem](lectures/01-learning.md) | Which prediction minimizes the loss the operator actually incurs? |
| 2 | [Regression, ridge and gradient descent](lectures/02-regression.md) | When two probes carry similar information, what does a fitted slope mean? |
| 3 | [Classification and probabilistic decisions](lectures/03-classification.md) | At what probability does inspection become worthwhile? |
| 4 | [Validation, leakage and evaluation](lectures/04-validation.md) | Will a held-out row represent a new specimen, a new machine or a future lot? |
| 5 | [Nearest neighbours and kernel machines](lectures/05-neighbours-kernels.md) | Which past cases count as close after changing a sensor's units? |
| 6 | [Trees, forests and boosting](lectures/06-trees-ensembles.md) | How much does a split reduce impurity, and why average several trees? |
| 7 | [Principal components and clustering](lectures/07-pca-clustering.md) | What can go missing when two correlated sensors are reduced to one score? |
| 8 | [Neural networks and backpropagation](lectures/08-neural-networks.md) | How does one observation change a weight in a hidden layer? |
| 9 | [Industrial monitoring under sensor error](lectures/09-industrial-monitoring.md) | Can a process shift be distinguished from an instrument bias with these readings? |
| 10 | [Observable and protected updates](lectures/10-governed-updates.md) | Which previously correct decisions are lost if the inspection policy changes? |

Each unit contains a worked example and three exercises with solutions. The [practical handouts](labs/README.md) explain the experiments, give reference outputs and identify decisions students should justify.

## Suggested 24-hour teaching plan for this edition

| Session | Time | In class | Student output |
|---|---:|---|---|
| 1 | 3 h | Python arrays, prediction time, units and loss (units 0–1) | Hand-check the coating predictor and write a prediction specification. |
| 2 | 3 h | Least squares, regularisation and correlated probes (unit 2, practical 1) | Compare errors and coefficient stability against a mean baseline. |
| 3 | 3 h | Logistic probabilities, asymmetric costs and metrics (units 3–4) | Derive a cost threshold and interpret a confusion matrix. |
| 4 | 3 h | Validation, distance and margins (units 4–5, practical 2) | Select logistic regression or nearest neighbours using training folds. |
| 5 | 3 h | Trees, bagging, forests and boosting (unit 6) | Calculate an impurity gain and compare candidate depths. |
| 6 | 3 h | Unsupervised structure (unit 7, practical 4) | Compare principal scores, reconstruction errors and cluster assignments. |
| 7 | 3 h | Backpropagation and model selection (unit 8, practical 3) | Compute a gradient and interpret one misclassified digit. |
| 8 | 3 h | [Textile inspection capstone](capstone/README.md) | Defend a policy using missed defects, unnecessary inspections and held-out cost. |

For an industrial version within the same 24 hours, use the sensor-error example in session 3, replace the second classifier comparison in session 4 with the vibration case, and use the paired policy audit as the decision exercise in session 8. The extended chapters support preparation and independent study.

## Run the Python material

From the repository root, create a Python 3.12 environment. The practicals use generated data or a dataset packaged with scikit-learn. Once the dependencies are installed, they run offline.

```bash
python -m venv .venv
# macOS or Linux
source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python labs/00_python.py
python labs/01_regression.py
python labs/02_classification.py
python labs/03_trees_and_networks.py
python labs/04_pca_clustering.py
python capstone/inspection.py
python labs/05_process_monitoring.py
python labs/06_policy_audit.py
python labs/07_vibration_orders.py
```

The [capstone brief and worked discussion](capstone/README.md) explain how to choose an inspection threshold on validation lots, compare it against constant policies and measure its cost on the final 12 lots. All project data are synthetic.

## Editable teaching materials

The [lecture sources](lectures/), [coursebook build files](edition/), [French slide source](slides/Diaporama_FR.tex) and [figure source](figures/draw_figures.py) accompany the PDFs.

The English coursebook uses Springer Nature’s `SNmono` monograph class v6.00 (11 November 2025), a 170 × 244 mm page and Liberation Serif. Chapter numbers 0–10 match the Python units. The French slides use Beamer at 16:9, with matching serif headings and Liberation Sans body text. Both are author-published teaching materials.

For the coursebook, install Pandoc 3, XeLaTeX (TeX Live), Liberation Serif/Sans/Mono and Latin Modern Math. Obtain `SNmono.cls` from the [monograph template supplied by Springer Nature](https://www.overleaf.com/latex/templates/template-for-springer-nature-monographs/jkmjvjrkqrpb). Place it next to `edition/coursebook.tex` or install it in your TeX tree, then run `python edition/build.py` from the repository root. To rebuild the French slides, run `xelatex Diaporama_FR.tex` twice from the `slides` directory. Regenerating the illustrations additionally requires Matplotlib.

## Project history

The tutorials I taught at UBS in 2017–2018 were part of a broader interest in industrial fault detection that I pursued during 2016–2023. In December 2026, I revised and shared the course materials with a textile inspection project that lets students put those ideas to work.

— Kim Phuc Tran
