import tkinter as tk
from pathlib import Path
import pandas as pd
from tkinter import filedialog
from RefactoredVersions.Titanic_Disaster import Benchmark, Config, DataLoader

ROOT = Path(__file__).resolve().parents[2]

class MLBenchmarkUI:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ML Benchmark")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)

        self.csv_path = tk.StringVar(
            value=str(ROOT / "CSVData/TitanicDisaster/titanic.csv")
        )

        self.target = tk.StringVar(value="Survived")

        self.seed = tk.IntVar(value=1234)
        self.test_size = tk.DoubleVar(value=0.20)

        self.use_cv = tk.BooleanVar(value=True)
        self.cv_folds = tk.IntVar(value=3)

        self.use_grid = tk.BooleanVar(value=False)
        self.hyperparameter_tests = tk.IntVar(value=5)

        self.scoring = tk.StringVar(value="f1")

        self.use_smote = tk.BooleanVar(value=True)
        self.smote_k = tk.IntVar(value=5)

        self.feature_engineering = tk.BooleanVar(value=False)

        self.saving_model = tk.BooleanVar(value=False)
        self.save_results = tk.BooleanVar(value=False)

        self.debug = tk.BooleanVar(value=True)

        self.status = tk.StringVar(value="Bereit.")

        self.build_ui()

    # ========================================================
    # UI
    # ========================================================

    def build_ui(self):

        # ----------------------------------------------------
        # Hauptcontainer
        # ----------------------------------------------------

        main = tk.Frame(self.root, padx=15, pady=15)
        main.pack(fill="both", expand=True)

        # ----------------------------------------------------
        # Dataset
        # ----------------------------------------------------

        dataset_frame = tk.LabelFrame(
            main,
            text="Dataset",
            padx=10,
            pady=10
        )

        dataset_frame.pack(fill="x", pady=(0, 10))

        tk.Label(
            dataset_frame,
            text="CSV:"
        ).grid(row=0, column=0, sticky="w")

        tk.Entry(
            dataset_frame,
            textvariable=self.csv_path
        ).grid(
            row=0,
            column=1,
            sticky="ew",
            padx=5
        )

        tk.Button(
            dataset_frame,
            text="Durchsuchen",
            command=self.select_csv
        ).grid(row=0, column=2)

        tk.Label(
            dataset_frame,
            text="Target:"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=(8, 0)
        )

        self.target_entry = tk.Entry(
            dataset_frame,
            textvariable=self.target
        )

        self.target_entry.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=5,
            pady=(8, 0)
        )

        dataset_frame.columnconfigure(1, weight=1)

        # ----------------------------------------------------
        # Training
        # ----------------------------------------------------

        training_frame = tk.LabelFrame(
            main,
            text="Training",
            padx=10,
            pady=10
        )

        training_frame.pack(fill="x", pady=(0, 10))

        tk.Label(
            training_frame,
            text="Seed:"
        ).grid(row=0, column=0, sticky="w")

        tk.Spinbox(
            training_frame,
            from_=0,
            to=999999,
            textvariable=self.seed,
            width=10
        ).grid(row=0, column=1, sticky="w")

        tk.Label(
            training_frame,
            text="Test Size:"
        ).grid(row=0, column=2, sticky="w", padx=(30, 0))

        tk.Spinbox(
            training_frame,
            from_=0.05,
            to=0.95,
            increment=0.05,
            textvariable=self.test_size,
            width=10
        ).grid(row=0, column=3, sticky="w")

        tk.Checkbutton(
            training_frame,
            text="Cross Validation",
            variable=self.use_cv
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(10, 0))

        tk.Label(
            training_frame,
            text="CV Folds:"
        ).grid(row=1, column=2, sticky="w", padx=(30, 0))

        tk.Spinbox(
            training_frame,
            from_=2,
            to=50,
            textvariable=self.cv_folds,
            width=10
        ).grid(row=1, column=3, sticky="w")

        tk.Checkbutton(
            training_frame,
            text="Random Search",
            variable=self.use_grid
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 0))

        tk.Label(
            training_frame,
            text="Search Iterations:"
        ).grid(row=2, column=2, sticky="w", padx=(30, 0))

        tk.Spinbox(
            training_frame,
            from_=1,
            to=1000,
            textvariable=self.hyperparameter_tests,
            width=10
        ).grid(row=2, column=3, sticky="w")

        # ----------------------------------------------------
        # Preprocessing
        # ----------------------------------------------------

        preprocessing_frame = tk.LabelFrame(
            main,
            text="Preprocessing",
            padx=10,
            pady=10
        )

        preprocessing_frame.pack(fill="x", pady=(0, 10))

        tk.Checkbutton(
            preprocessing_frame,
            text="SMOTE",
            variable=self.use_smote
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            preprocessing_frame,
            text="SMOTE k-neighbors:"
        ).grid(row=0, column=1, sticky="w", padx=(30, 0))

        tk.Spinbox(
            preprocessing_frame,
            from_=1,
            to=50,
            textvariable=self.smote_k,
            width=10
        ).grid(row=0, column=2, sticky="w")

        tk.Checkbutton(
            preprocessing_frame,
            text="Feature Engineering vergleichen",
            variable=self.feature_engineering
        ).grid(
            row=1,
            column=0,
            columnspan=3,
            sticky="w",
            pady=(10, 0)
        )

        # ----------------------------------------------------
        # Scoring
        # ----------------------------------------------------

        scoring_frame = tk.LabelFrame(
            main,
            text="Scoring",
            padx=10,
            pady=10
        )

        scoring_frame.pack(fill="x", pady=(0, 10))

        tk.Label(
            scoring_frame,
            text="Metric:"
        ).pack(side="left")

        scoring_box = tk.OptionMenu(
            scoring_frame,
            self.scoring,
            "f1",
            "precision",
            "accuracy"
        )

        scoring_box.pack(side="left", padx=10)

        # ----------------------------------------------------
        # Saving
        # ----------------------------------------------------

        saving_frame = tk.LabelFrame(
            main,
            text="Output",
            padx=10,
            pady=10
        )

        saving_frame.pack(fill="x", pady=(0, 10))

        tk.Checkbutton(
            saving_frame,
            text="Models speichern",
            variable=self.saving_model
        ).pack(side="left")

        tk.Checkbutton(
            saving_frame,
            text="Results speichern",
            variable=self.save_results
        ).pack(side="left", padx=20)

        tk.Checkbutton(
            saving_frame,
            text="Debug",
            variable=self.debug
        ).pack(side="left")

        # ----------------------------------------------------
        # Results
        # ----------------------------------------------------

        result_frame = tk.LabelFrame(
            main,
            text="Output",
            padx=10,
            pady=10
        )

        result_frame.pack(
            fill="both",
            expand=True,
            pady=(0, 10)
        )

        self.output = tk.Text(
            result_frame,
            wrap="none"
        )

        self.output.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar = tk.Scrollbar(
            result_frame,
            command=self.output.yview
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.output.configure(
            yscrollcommand=scrollbar.set
        )

        # ----------------------------------------------------
        # Bottom
        # ----------------------------------------------------

        bottom = tk.Frame(main)
        bottom.pack(fill="x")

        tk.Label(
            bottom,
            textvariable=self.status
        ).pack(side="left")

        self.start_button = tk.Button(
            bottom,
            text="Benchmark starten",
            command=self.start_benchmark,
            width=20
        )

        self.start_button.pack(side="right")

    # ========================================================
    # CSV
    # ========================================================

    def select_csv(self):

        path = filedialog.askopenfilename(
            title="CSV auswählen",
            filetypes=[
                ("CSV Dateien", "*.csv"),
                ("Alle Dateien", "*.*")
            ]
        )

        if not path:
            return

        self.csv_path.set(path)

        # Versuch Target-Spalten automatisch zu erkennen
        try:
            df = pd.read_csv(path, nrows=5)

            self.output.insert(
                "end",
                f"Dataset geladen:\n{path}\n\n"
            )

            self.output.insert(
                "end",
                "Spalten:\n"
            )

            for column in df.columns:
                self.output.insert(
                    "end",
                    f"  - {column}\n"
                )

            self.output.insert(
                "end",
                "\n"
            )

        except Exception as error:

            self.output.insert(
                "end",
                f"Fehler beim Lesen der CSV:\n{error}\n"
            )

    # ========================================================
    # Config
    # ========================================================

    def create_config(self) -> Config:

        return Config(

            target=self.target.get(),

            csv_path=self.csv_path.get(),

            seed=self.seed.get(),

            test_size=self.test_size.get(),

            use_cv=self.use_cv.get(),

            cross_validation_amount=self.cv_folds.get(),

            use_grid=self.use_grid.get(),

            hyperparameter_test_amount=self.hyperparameter_tests.get(),

            scoring_result=self.scoring.get(),

            refit=self.scoring.get(),

            use_smote=self.use_smote.get(),

            smote_k_neighbors=self.smote_k.get(),

            compare_feature_engineering=self.feature_engineering.get(),

            debug=self.debug.get(),

            verbose=0,

            n_jobs=1,

            base_dir=ROOT,

            saving_model=self.saving_model.get(),

            save_results=self.save_results.get(),

            use_tkinter=False,
        )

    # ========================================================
    # Benchmark
    # ========================================================

    def start_benchmark(self):

        self.start_button.config(
            state="disabled"
        )

        self.status.set(
            "Benchmark läuft..."
        )

        self.output.delete(
            "1.0",
            "end"
        )

        import threading

        try:
            config = self.create_config()
        except (ValueError, tk.TclError) as error:
            self.output.insert("end", f"Ungültige Einstellungen: {error}")
            self.status.set("Fehler.")
            self.start_button.config(state="normal")
            return

        thread = threading.Thread(
            target=self.run_benchmark,
            args=(config,),
            daemon=True
        )

        thread.start()

    def run_benchmark(self, config: Config):

        try:

            self.write_output(
                "============================================================\n"
                "ML BENCHMARK\n"
                "============================================================\n\n"
            )

            self.write_output(
                f"Dataset: {config.csv_path}\n"
                f"Target: {config.target}\n\n"
            )

            data = DataLoader(config).load()

            self.write_output(
                f"Dataset Shape: {data.df.shape}\n\n"
            )

            self.write_output(
                f"Numerical:\n"
                f"{data.numerical_columns}\n\n"
            )

            self.write_output(
                f"Categorical:\n"
                f"{data.categorical_columns}\n\n"
            )

            benchmark = Benchmark(
                config,
                data
            )

            results = benchmark.run()

            benchmark.save_best_models()

            self.write_output(
                "\n============================================================\n"
                "BENCHMARK RESULTS\n"
                "============================================================\n\n"
            )

            self.write_output(
                results.to_string(index=False)
            )

            self.root.after(
                0,
                lambda: self.status.set(
                    "Benchmark abgeschlossen."
                )
            )

        except Exception as error:

            self.write_output(
                "\n\n============================================================\n"
                "ERROR\n"
                "============================================================\n\n"
                f"{type(error).__name__}: {error}\n"
            )

            self.root.after(
                0,
                lambda: self.status.set(
                    "Fehler."
                )
            )

        finally:

            self.root.after(
                0,
                lambda: self.start_button.config(
                    state="normal"
                )
            )

    # ========================================================
    # Thread-sicherer Output
    # ========================================================

    def write_output(self, text):

        self.root.after(
            0,
            lambda: self.output.insert(
                "end",
                text
            )
        )

        self.root.after(
            0,
            lambda: self.output.see(
                "end"
            )
        )

    # ========================================================
    # Start
    # ========================================================

    def run(self):

        self.root.mainloop()


if __name__ == "__main__":
    MLBenchmarkUI().run()
