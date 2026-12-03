# Retail Customer & Sales Intelligence

Devanshi Dave's guided portfolio project. **Current checkpoint: Lesson 1, source inspection.** Snowflake, dbt models, dashboards, forecasting, AI analysis and publication are future work.

## Start

First check your Mac using `python3 --version` and `git --version` and share the results with your learning guide. These instructions target Python 3.11+. Resolve a missing or older Python installation before installing dependencies.

Open `data/samples/first_15_lines.csv` to see a small, intentionally selected source preview. For analysis always use the full workbook; this preview is not representative of the whole dataset.

## Once Python is verified

In Terminal, type `cd `, drag the extracted `retail_customer_sales` folder into the Terminal window, and press Return. Run these lines separately:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m jupyterlab
```

The virtual environment keeps this project's packages together. JupyterLab opens a local notebook interface. Open `notebooks/01_understand_the_data.ipynb`. Use Shift+Enter to run each code cell, top to bottom. Restart the kernel and run all cells to check reproducibility after editing.

## Included

- `data/raw/online_retail.xlsx`: original workbook, unchanged.
- `data/samples/first_15_lines.csv`: teaching preview.
- `notebooks/01_understand_the_data.ipynb`: executed walkthrough with saved outputs.
- `docs/lesson_01.md`: first business case and exercise.
- `DATA_SOURCES.md`: attribution, retrieval details and checksum.
- `reports/lesson_01_checks.json`: reproducibility evidence from the full workbook.

## Build direction

Python inspection -> Snowflake SQL -> dbt transformations and tests -> Tableau dashboard -> GitHub case study. Forecasting, an evaluated AI brief and Databricks are later extensions.

Keep source data unchanged. Do not delete missing customer IDs, negative quantities or duplicate-looking records before defining their analytical meaning. Do not claim profit without cost data or causal price effects from observed sales alone.

## Validation status

The Python code cells were checked sequentially in an in-process interpreter, with outputs saved to the notebook. A standard Jupyter kernel could not start in the authoring environment because kernel networking was restricted. Notebook schema validation passed. A rendered visual check was unavailable because the browser executable was absent. Opening the notebook in local JupyterLab and choosing Restart Kernel and Run All Cells remains the interactive execution/display check. The setup commands above provide that path.
