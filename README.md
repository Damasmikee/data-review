# ETL Pipeline Demo

This project demonstrates a simple **ETL (Extract, Transform, Load)** pipeline using Python and SQLite.

## Steps
1. **Extract**: Load sample CSV data from `data/sample_data.csv`
2. **Transform**: Clean and standardize the dataset
3. **Load**: Save transformed data into a SQLite database (`output/etl_output.db`)

## How to Run
```bash
cd scripts
python etl_pipeline.py
```

The cleaned dataset will be stored in the SQLite database in `output/etl_output.db`.

## Tools Used
- Python (pandas, sqlite3)
- CSV for input
- SQLite for storage

This project can be used as proof of **ETL pipeline experience**.
