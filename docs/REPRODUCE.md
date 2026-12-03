# Reproduce the retail analytics checkpoint

This guide describes the configured Python, Snowflake and dbt workflow. It assumes access to a personal Snowflake account and permission to use SYSADMIN. A trial is time-limited, and warehouse/storage usage consumes its balance. The pipeline's original development was validated on macOS with Python 3.12, dbt Core 1.12.8 and dbt-snowflake 1.12.6.

## 1. Obtain the fixed source

Follow `DATA_SOURCES.md` in the project root. Extract the workbook, name it `online_retail.xlsx`, and place it in `data/raw/`. Raw data is excluded from Git; sample rows remain in `data/samples/`.

The original workbook SHA-256 is `43465a06f2ccf7c8b5bd2892bc7defb52f97487934fe93b16ae4c3936424676d`. On a Mac, verify it with `shasum -a 256 data/raw/online_retail.xlsx`. This is a historical snapshot, not a live retail feed.

## 2. Export the records

From the project root, use a Python 3.12 environment. The original notebook environment was named `retail-analytics`:

```bash
conda create --name retail-analytics python=3.12 pip -y
conda activate retail-analytics
python -m pip install -r requirements.txt
python scripts/export_source_csv.py
```

If the environment already exists, activate it instead of recreating it. The export produces `data/raw/online_retail.csv`, with all 541,909 source rows and no pandas index. It preserves source records while changing file format and standardizing date serialization. It does not change the original Excel file. To repeat the exploratory notebook, launch JupyterLab from the project root and run `notebooks/01_understand_the_data.ipynb` from top to bottom.

## 3. Create the Snowflake objects

Open `sql/01_snowflake_setup.sql` and execute its contents in Snowflake's SQL editor. This creates missing infrastructure and an empty raw table. It is not a data reload or reset script: existing tables and warehouse settings remain unchanged.

The RAW, STAGING and MARTS schemas reflect the manual SQL learning stage. Current dbt development outputs all use DBT_DEV; folder names do not change this destination. Storing the source as VARCHAR is our project choice; staging explicitly parses numeric and timestamp values.

## 4. Load the CSV once

In Snowflake, use Ingestion / Add Data / Load data into a Table (or the Home upload-local-files action). Select the CSV and existing destination `RETAIL_ANALYTICS.RAW.ONLINE_RETAIL`, using `RETAIL_WH`.

Review the eight name-matched VARCHAR columns, comma delimiter, double-quote text enclosure, recognized header, and empty-field handling. Keep abort-on-error behavior. Before an initial append, check that the table is empty. If it already contains the expected source, do not append the same records again. If another count appears, investigate instead of resetting or reloading blindly.

After loading, reconcile:

```sql
SELECT COUNT(*) AS source_rows,
       COUNT_IF(NULLIF(CUSTOMERID, '') IS NULL) AS missing_customer_ids,
       COUNT_IF(NULLIF(DESCRIPTION, '') IS NULL) AS missing_descriptions,
       COUNT_IF(UPPER(INVOICENO) LIKE 'C%') AS cancellation_lines
FROM RETAIL_ANALYTICS.RAW.ONLINE_RETAIL;
```

Expected: 541,909; 135,080; 1,454; 9,288 respectively. Row-count agreement is necessary but does not establish full value-level equivalence.

## 5. Configure dbt authentication locally

Install the pinned dbt tools in a separate Python 3.12 environment:

```bash
conda create --name dbt-retail python=3.12 pip -y
conda activate dbt-retail
python -m pip install -r retail_dbt/requirements-dbt.txt
```

Generate an encrypted PKCS#8 RSA key outside this repository and register its public key with the intended Snowflake user. Follow the official instructions: https://docs.snowflake.com/en/user-guide/key-pair-auth . Keep the private key and its passphrase local.

Use `retail_dbt/profiles.example.yml` as a template for the `retail_dbt` profile in `~/.dbt/profiles.yml`. Preserve any other profiles already present. Replace the account placeholder with your organization-account identifier and use the user's **LOGIN_NAME**. `CURRENT_USER()` returns an object name that may differ. The project's observed JWT error was resolved by using LOGIN_NAME.

Set these variables in the same shell session used to run dbt. In macOS's zsh:

```bash
read "DBT_PRIVATE_KEY_PATH?Absolute path to your private key: "
export DBT_PRIVATE_KEY_PATH
read -s "DBT_ENV_SECRET_KEY_PASSPHRASE?Private-key passphrase: "
export DBT_ENV_SECRET_KEY_PASSPHRASE
```

Enter the absolute private-key path and its passphrase at the prompts, not in command text. The first variable identifies the file; the second supplies the secret without writing it into the project. Variables must be set again in a new shell session unless managed by another local secrets mechanism.

## 6. Build and test the retail workflow

```bash
cd retail_dbt
dbt debug
dbt build --select +monthly_sales
```

The selective build includes our four retail models and eight associated tests. Starter example models are still present in the project and are outside this selection; they are not part of the retail analysis. All four retail outputs are views in `RETAIL_ANALYTICS.DBT_DEV`.

Expected sales-line totals: 524,878 lines; 19,960 distinct invoices; GBP 10,642,110.80. The snapshot test applies only to this fixed source and agreed sales definition. If the dataset changes, validate a new baseline independently.

```sql
SELECT COUNT(*) AS lines,
       COUNT(DISTINCT INVOICE_NO) AS invoices,
       ROUND(SUM(LINE_AMOUNT_GBP), 2) AS value_gbp
FROM RETAIL_ANALYTICS.DBT_DEV.SALES_CANDIDATE_LINES;
```

## 7. Review documentation

From the dbt folder with the connection configured:

```bash
dbt docs generate
dbt docs serve --port 8080
```

Open http://localhost:8080 and inspect monthly_sales and its upstream lineage. The server occupies that Terminal until stopped with Control+C. Use another shell for new commands. Generated documentation, logs and target artifacts are excluded from Git and can be recreated.

## Validation limits

The original pipeline's saved execution log shows four retail view models and eight data tests completed successfully. These reproduction files package the reviewed setup and export steps; the SQL setup has not been replayed against a second fresh Snowflake account by the authoring assistant. Authentication and account privileges remain environment-specific prerequisites. Data tests cover defined rules, not every possible accounting or data-quality issue.
