# ML Benchmark Desktop

A Tkinter front end for the repository's existing scikit-learn classification benchmark. Pick a CSV and target column, set the split and scoring options, and compare the models without editing Python settings for each run.

## Run

From the repository root, install the ML packages listed in the [main quick start](../../README.md#machine-learning-titanic-with-the-included-dataset). Your Python installation also needs Tkinter (on Fedora, the package is commonly called python3-tkinter).

```bash
python -m Projects.MLBenchmarkUI.app
```

The included Titanic CSV is the default. The interface renders model metrics in its output panel; CSV export and model saving are optional. The benchmark runs in a background thread. This is a desktop prototype for binary classification, not a general AutoML service.

[GUI source](app.py) · [Classification backend](../../RefactoredVersions/Titanic_Disaster.py)
