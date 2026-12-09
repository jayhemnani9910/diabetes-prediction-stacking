# Rehab notes

## Safe run command

```
OUT=$(mktemp -d) && uv run --no-project \
  --with scikit-learn --with pandas --with numpy \
  --with seaborn --with matplotlib \
  --with nbconvert --with nbformat --with ipykernel \
  jupyter nbconvert --to notebook --execute project.ipynb \
  --output-dir "$OUT" --ExecutePreprocessor.timeout=3600 && echo "wrote $OUT/project.ipynb"
```

This runs every cell of the notebook top to bottom in a throwaway environment and
writes the executed copy outside the repo, so the committed `project.ipynb` is not
modified. The only network call is the dataset download from OpenML on the first run. Nothing here spends money or publishes.

Note: the command above ignores `requirements.txt` and pins nothing.
It resolves to whatever is current. That is deliberate for a rehab run, because the
question being asked is whether the notebook still works today.

## What success looks like

Exits 0. Every cell runs with no exception. Nothing in the output says "fits failed".
The last cell prints two lines, of the form:

```
- Accuracy of 'Our Model', for Diabetes Prediction (On Training Data) is : 0.8xxxx
- Accuracy of 'Our Model', for Diabetes Prediction (On Testing Data) is : 0.7xxxx
```

Every model is seeded, so two runs give the same numbers. The current numbers live in README.md.

The stored cell outputs are the GitHub Pages demo, so re-run and commit them whenever a code cell changes.

The run takes a while. The stacking cell refits all five search objects on 4 CV folds
each, so it repeats the whole hyperparameter search several times over.

## Test command

```
python tests/check_results.py out/project.ipynb
```

Run it on the executed copy. It checks the test accuracies against the README. CI (`.github/workflows/ci.yml`) runs ruff, the notebook and this check on every push and pull request.

## Do not run

- `.github/workflows/pages.yml` and anything that triggers it. It publishes to GitHub
  Pages at https://jayhemnani9910.github.io/diabetes-prediction-stacking/
- `git push`. The live demo page is built from whatever lands on `main`.

## Needs credentials

None. The notebook downloads the dataset from OpenML (dataset 37) on the first run and scikit-learn caches it.

## Known broken, leave alone

Nothing declared yet.
