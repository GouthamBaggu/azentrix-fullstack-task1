import pandas as pd
import sqlite3
import logging

logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def extract_data():

    url = "https://raw.githubusercontent.com/datasets/population/master/data/population.csv"

    df = pd.read_csv(url)

    return df


def transform_data(df):

    # Handle null values
    df.fillna(0, inplace=True)

    # Normalize column names
    df.columns = df.columns.str.lower()

    # Derived column 1
    df["population_millions"] = df["value"] / 1000000

    # Derived column 2
    df["population_category"] = df["value"].apply(
        lambda x: "High" if x > 100000000 else "Medium" if x > 10000000 else "Low"
    )

    return df


def load_data(df):

    conn = sqlite3.connect(
        "database/etl_data.db"
    )

    df.to_sql(
        "users_data",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()


def run_pipeline():

    try:

        df = extract_data()

        transformed_df = transform_data(df)

        transformed_df.to_csv(
            "data/cleaned_data.csv",
            index=False
        )

        load_data(transformed_df)

        logging.info(
            f"SUCCESS | Rows Loaded: {len(transformed_df)}"
        )

        print("Pipeline executed successfully!")

    except Exception as e:

        logging.error(
            f"FAILED | Error: {str(e)}"
        )

        print("Pipeline failed!")


if __name__ == "__main__":
    run_pipeline()