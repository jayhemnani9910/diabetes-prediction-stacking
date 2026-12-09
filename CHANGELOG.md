# Changelog

All notable changes to this project are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- AUC column in the results tables, a cell that prints the data types, and the stacking model in the ROC plot, which is now drawn in a loop.
- "Beyond accuracy" section: an always-"no" baseline, recall, precision, F1, bootstrap intervals and a McNemar test of stacking against the Decision Tree.

### Changed
- The notebook downloads the dataset from OpenML (dataset 37) instead of reading `diabetes.csv`, which is removed. Same 768 rows in the same order.
- The Pages site runs the notebook, checks the results and publishes that run, with pinned dependencies.
- Zero filling moved inside each model's pipeline, so cross-validation folds no longer see the mean of the rows they are scored on. Random Forest drops from 74.03% to 72.73% and stacking rises from 71.43% to 75.32%.
- The ANN search varies `learning_rate_init`. It used to vary `learning_rate`, which the default Adam solver ignores, so both candidates were the same model. The ANN keeps 68.40%; stacking rises from 75.32% to 76.19%.
- `tests/check_results.py` also checks the results tables in the README and the notebook.
- Correlations leave out the zeros that mean "missing", which changes the strongest pairs.
- Searches raise on a failed fit instead of scoring it 0.

## 2026-11-06 (v0.1.0)

### Added
- CI that lints the notebook, runs every cell and checks the test accuracies against the README.
- `requirements.txt` with the versions the notebook was last run with.
- Contributing guide, issue and pull request templates.

## 2026-10-06

### Fixed
- Logistic Regression, SVM and ANN now scale features first.
- Every search uses 10-fold CV with 3 repeats.
- The ROC plot includes SVM.
- README and notebook numbers match the stored run.

### Added
- Results table at the top of the notebook.

## 2026-08-28

### Fixed
- Test set is imputed with training statistics, and Pregnancies is no longer imputed.
- Removed invalid values from the SVM and decision tree grids, and the deprecated Logistic Regression penalty parameter.
- Naive Bayes learns class priors from the data.
- Removed lines that scored each model against itself.
- Every model is seeded, so two runs give the same numbers.
- README reported 82.68% and named the wrong meta model. It now reports the measured result: stacking does not beat the base models.
- The Pages workflow had invalid YAML and never ran.

## 2025-12-18

### Added
- Notebook, dataset and README from the 2021 paper.
- GitHub Pages workflow that publishes the executed notebook.
