import getpass
import os
from contextlib import closing
from pathlib import Path

import snowflake.connector


def get_connection():
    key_path = Path(
        os.environ.get(
            "DBT_PRIVATE_KEY_PATH",
            "~/.dbt/keys/retail_dbt_key.p8"
        )
    ).expanduser()

    if not key_path.is_file():
        raise FileNotFoundError(f"Private key not found: {key_path}")

    passphrase = getpass.getpass("Private-key passphrase: ")

    return snowflake.connector.connect(
        account=os.environ["SNOWFLAKE_ACCOUNT"],
        user=os.environ["SNOWFLAKE_USER"],
        authenticator="SNOWFLAKE_JWT",
        private_key_file=str(key_path),
        private_key_password=passphrase,
        role="SYSADMIN",
        warehouse="RETAIL_WH",
        database="RETAIL_ANALYTICS",
        schema="DBT_DEV",
        login_timeout=30,
        session_parameters={
            "QUERY_TAG": "retail_portfolio_python"
        }
    )


def main():
    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT COUNT(*)
                FROM RETAIL_ANALYTICS.DBT_DEV.SALES_CANDIDATE_LINES
            """)
            row_count = cursor.fetchone()[0]
            print(f"Connected. Sale-candidate lines: {row_count:,}")

            if row_count != 524878:
                raise ValueError(
                    "Row count differs from the validated snapshot."
                )

            print("Connection and snapshot row-count checks passed.")


if __name__ == "__main__":
    main()
