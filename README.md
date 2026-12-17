# Marcel Maurer | Python, Machine Learning & Local AI

I build Python tools for applied machine learning, local AI and Blender workflows. This portfolio collects working examples, source snapshots and clearly labeled experiments.

## Featured projects

| Project | What it shows | Where to start |
| --- | --- | --- |
| **Credit card fraud detection** | Evaluation on imbalanced data: stratified splits, fold-local resampling, and precision, recall and F1 | [Classification code](RefactoredVersions/CreditFraud.py) · [Dataset instructions](CSVData/CreditFraud/credit_fraud_link.txt) |
| **BRUNNO** | Local text and vision model integration: llama.cpp, GGUF, subprocess management and an OpenAI-compatible local API | [Project setup and limitations](AI_Agent/README.md) · [Server code](AI_Agent/external_subprocess_run.py) |
| **Blender 5.x add-on** | Python tooling packaged for Blender, including runtime assets and tests | [Portfolio snapshot and install guide](BlenderEngineCustomAddon/README.md) |
| **ML Benchmark Desktop** | Tkinter interface for choosing a CSV, configuring a classification run and comparing results | [Quick start](Projects/MLBenchmarkUI/README.md) · [GUI source](Projects/MLBenchmarkUI/app.py) |
| **Time Portal Solver** | A standalone grid simulation with time offsets, consistency checks and ten unit tests | [How it works](Projects/TimePortalSolver/README.md) · [Core rules](Projects/TimePortalSolver/rules.py) |

## Run something quickly

### Machine learning: Titanic with the included dataset

From the repository root on Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy pandas scipy scikit-learn imbalanced-learn joblib matplotlib seaborn tqdm
python RefactoredVersions/Titanic_Disaster.py
```

For the desktop interface, install Tk support for your distribution if necessary and run:

```bash
python -m Projects.MLBenchmarkUI.app
```

### Pure Python: Time Portal Solver tests

```bash
python -m unittest Projects.TimePortalSolver.test_rules -v
```

No Blender installation or extra Python packages are needed for the solver.

## Machine-learning workflow

The classification scripts build preprocessing and optional resampling into the training pipeline, keeping learned transforms and sampling within the training folds. They compare Logistic Regression, Linear SVM, Decision Tree and Random Forest, with XGBoost available when installed. Cross-validation, optional randomized search and held-out test scores are reported separately. Use the held-out results for final evaluation, not feature or model selection.

| Example | Dataset | Target |
| --- | --- | --- |
| [Titanic](RefactoredVersions/Titanic_Disaster.py) | [Included CSV](CSVData/TitanicDisaster/titanic.csv) | Survived |
| [Bank churn](RefactoredVersions/BankChurn.py) | Included CSV archive in [CSVData](CSVData/) | Exited |
| [Credit fraud](RefactoredVersions/CreditFraud.py) | [Download separately](CSVData/CreditFraud/credit_fraud_link.txt) | Class |

Each script has a configuration for dataset paths, folds, scoring and model export. For a faster first run, disable hyperparameter search with `use_grid=False`. The optional feature-engineering branch currently passes the input through unchanged, so it is not evidence of improved features.

## Other work

- [3DPrimeAgent](3DPrimeAgent/README.md): PyTorch reinforcement-learning prototype using a dueling DQN-style architecture; the game environment is unfinished.
- [ML experiment notebook](OwnVersion.ipynb) and [practice notebooks](Practice/): learning work and evaluation experiments; the main notebook needs a local dataset path.
- [ML utilities](MLUtilitys/MLUtilitys.py): experimental Python helper code.
- [Course certificates](Zertificates/): learning records.

BRUNNO is an experimental integration demo. Its desktop UI was built with AI tooling; model weights and private configuration are not included. See [BRUNNO setup](AI_Agent/README.md) for requirements. The [full dependency list](requirements.txt) includes local AI packages that are not needed for the standalone solver or the basic ML quick start.
