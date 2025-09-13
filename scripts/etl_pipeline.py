import pandas as pd
import sqlite3
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "sample_data.csv")
DB_PATH = os.path.join(BASE_DIR, "output", "etl_output.db")

def extract():
    print("Extracting data...")
    return pd.read_csv(DATA_PATH)

def transform(df):
    print("Transforming data...")
    # Fill missing salary with median
    df['salary'] = df['salary'].fillna(df['salary'].median())
    # Standardize column names
    df.columns = [col.strip().lower() for col in df.columns]
    return df

def load(df):
    print("Loading data to SQLite...")
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("employees", conn, if_exists="replace", index=False)
    conn.close()

if __name__ == "__main__":
    df = extract()
    df = transform(df)
    load(df)
    print("ETL pipeline completed successfully! Database saved at:", DB_PATH)
