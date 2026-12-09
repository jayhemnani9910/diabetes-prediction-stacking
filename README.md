# Diabetes Prediction using Stacking

![Walkthrough of real notebook outputs](docs/demo.gif)

Predicts diabetes from 8 health measurements by stacking six classifiers. Code for our 2021 paper.

```
git clone https://github.com/jayhemnani9910/diabetes-prediction-stacking.git && cd diabetes-prediction-stacking && pip install -r requirements.txt && jupyter nbconvert --to notebook --execute project.ipynb --output-dir out
```

[![CI](https://github.com/jayhemnani9910/diabetes-prediction-stacking/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/jayhemnani9910/diabetes-prediction-stacking/actions/workflows/ci.yml)

The executed notebook, with every output, is at https://jayhemnani9910.github.io/diabetes-prediction-stacking/

## Usage

It needs Python 3.12 or newer (CI uses 3.14). The line above runs every cell and writes the executed copy to `out/project.ipynb`, leaving the committed notebook alone. It takes a few minutes, most of it in the stacking cell. To read or edit it, open `project.ipynb` in Jupyter. To check a run against the numbers below:

```
python tests/check_results.py out/project.ipynb
```

## Results

Test accuracy and ROC AUC on the 231-row held-out set (30% of the data):

| Model | Test accuracy | AUC |
|---|---|---|
| Stacking ("Our Model") | 76.19% | 0.81 |
| Decision Tree | 75.76% | 0.79 |
| SVM | 74.46% | 0.80 |
| Gaussian NB | 74.03% | 0.80 |
| Logistic Regression | 73.59% | 0.80 |
| Random Forest | 72.73% | 0.79 |
| ANN | 68.40% | 0.73 |

Stacking comes first, one patient ahead of the Decision Tree (176 against 175 of 231 right).

The ranking is not worth much either way. With 231 test rows, one percentage point is about 2 patients, and most of these models sit within a couple of points of each other. This dataset and setup are not enough to declare a winner. The interesting part is the stacking construction, not the score.

The notebook's "Beyond accuracy" section puts numbers on that. A model that always says "no" scores 65.37%. Stacking's 95% bootstrap interval runs from 71.0% to 81.4% and the Decision Tree's from 70.6% to 81.4%, and a McNemar test of the two gives p = 1.00. Stacking finds fewer of the 80 diabetic patients (45 against 49) and raises fewer false alarms (20 against 25). The models are also ranked on the same test set they are scored on, which flatters whichever comes first.

## How it works

A stacking model has two levels. The level-0 (base) models each make a prediction, and a level-1 (meta) model learns how to combine them.

1. Download the Pima data from OpenML (768 rows) and split it 70/30 with a fixed seed.
2. Zeros in Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction and Age are missing values, so they are filled with the mean of the training rows. The filling sits inside each model's pipeline, so every cross-validation fold uses the mean of its own training rows. Pregnancies is left alone, since 0 is a real value there.
3. Train six level-0 models:
   - Gaussian Naive Bayes
   - Random Forest
   - Decision Tree
   - SVM
   - ANN (scikit-learn `MLPClassifier`)
   - Logistic Regression

   All but Naive Bayes are tuned with `RandomizedSearchCV` over 10-fold CV with 3 repeats. Logistic Regression, SVM and ANN scale the features first (`StandardScaler`), since they are sensitive to scale. The tree models and Naive Bayes use the raw features.
4. Stack them with scikit-learn's `StackingClassifier`, with a Random Forest as the level-1 model and 4-fold CV.

Every model sets `random_state = 42`, so the notebook gives the same answer every time. CI runs the whole notebook on every push and checks the test accuracies above.

## Dataset

The notebook downloads the Pima Indians Diabetes Database from [OpenML dataset 37](https://www.openml.org/d/37) with scikit-learn's `fetch_openml`. The first run needs internet; after that scikit-learn caches it in `~/scikit_learn_data`. The data are 768 patients, all women of Pima Indian heritage aged 21 or older, with 8 measurements each and whether they showed signs of diabetes. The original owner is the National Institute of Diabetes and Digestive and Kidney Diseases. Vincent Sigillito (Johns Hopkins APL) donated it to the UCI Machine Learning Repository in 1990. UCI has since taken it down; OpenML still hosts it with the original notes. The notebook's feature definitions come from a Kaggle copy. The repo does not include the data, and the MIT license does not cover it. It was first described in:

> Smith, J.W., Everhart, J.E., Dickson, W.C., Knowler, W.C., and Johannes, R.S. (1988). Using the ADAP learning algorithm to forecast the onset of diabetes mellitus. *Proceedings of the Annual Symposium on Computer Application in Medical Care*, 261-265.

## Limitations

- The data are 768 Pima Indian women aged 21 or older. Nothing here says how the models do for anyone else.
- Many values are missing and filled with the training mean: Insulin is 0 in 374 rows (49%) and SkinThickness in 227 (30%).
- There is one 70/30 split with 231 test rows. With the models this close, a different split could change the ranking.
- This reproduces a paper's method. It is not a medical tool.

## Paper

> V. O. Khilwani, V. Gondaliya, S. Patel, J. Hemnani, B. Gandhi and S. K. Bharti, "Diabetes Prediction, using Stacking Classifier," *2021 International Conference on Artificial Intelligence and Machine Vision (AIMV)*, 2021, pp. 1-6, doi: [10.1109/AIMV53313.2021.9670920](https://doi.org/10.1109/AIMV53313.2021.9670920).

The results above come from the fixed and seeded notebook in this repo, not from the paper.

## Contributors & Authors

Vinay Khilwani, Vasu Gondaliya, Shreya Patel, Jay Hemnani & Bhuvan Gandhi

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensed, see [LICENSE](LICENSE).
