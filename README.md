# Python et machine learning

**Kim Phuc Tran · Université Bretagne Sud (UBS), France · Licence 3 · 24 h TD**

Kim Phuc Tran developed and taught this course in **2017–2018**. This **December 2026 teaching edition** brings together the lecture notes, a French classroom slide deck, Python practicals and a textile inspection project. The [teaching and editorial history](HISTORY.md) records both dates.

Kim Phuc Tran’s teaching appointment at UBS ran from December 2017 to August 2018. These tutorials formed part of the teaching he had developed since 2009, beginning with engineering mathematics and automatic control in Vietnam. He joined ENSAIT in September 2018. [Teaching record, §1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

[English coursebook (PDF)](edition/Machine_Learning_UBS.pdf) · [Diaporama en français (PDF)](slides/Diaporama_FR.pdf) · [Python practicals](labs/README.md) · [Français](guide/FR.md) · [Nederlands](guide/NL.md) · [Tiếng Việt](guide/VI.md)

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
```

The [capstone brief and worked discussion](capstone/README.md) explain how to choose an inspection threshold on validation lots, compare it against constant policies and measure its cost on the final 12 lots. All project data are synthetic.

## Editable teaching materials

The [lecture sources](lectures/), [coursebook build files](edition/), [French slide source](slides/Diaporama_FR.tex) and [figure source](figures/draw_figures.py) accompany the PDFs.

To rebuild the coursebook, install Pandoc 3 and XeLaTeX with the standard LaTeX packages and Latin Modern fonts, then run `python edition/build.py` from the repository root. To rebuild the slides, run `xelatex Diaporama_FR.tex` twice from the `slides` directory. Regenerating the illustrations additionally requires Matplotlib.
