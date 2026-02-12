
import os
from dotenv import load_dotenv
import pandas as pd
import snowflake.connector

load_dotenv()

conn = snowflake.connector.connect(
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    warehouse="COMPUTE_WH",
    database="SC_PROJECT",
    schema="BRONZE"
)

def load_csv_to_snowflake(csv_file, table_name):
    # Load CSV into DataFrame
    df = pd.read_csv(csv_file)
    
    # Save to temporary CSV for stage
    staged_csv = f"staged_{table_name.lower()}.csv"
    df.to_csv(staged_csv, index=False)
    
    cs = conn.cursor()
    try:
        # Upload CSV to Snowflake stage
        print(f"Uploading {staged_csv} to Snowflake stage...")
        cs.execute(f"PUT file://{staged_csv} @%{table_name.upper()} OVERWRITE = TRUE")
        
        # Copy into target table
        print(f"Copying data into BRONZE.{table_name.upper()} table...")
        cs.execute(f"""
            COPY INTO {table_name.upper()}
            FROM @%{table_name.upper()}
            FILE_FORMAT = (TYPE = CSV FIELD_OPTIONALLY_ENCLOSED_BY='"' SKIP_HEADER = 1)
        """)
        
        print(f"Successfully loaded {len(df)} rows into BRONZE.{table_name.upper()}!")
    finally:
        cs.close()

load_csv_to_snowflake("sc_project/source_stores.csv", "SOURCE_STORES")
load_csv_to_snowflake("sc_project/source_deliveries_actual.csv", "SOURCE_DELIVERIES_ACTUAL")
load_csv_to_snowflake("sc_project/source_equipment.csv", "SOURCE_EQUIPMENT")
load_csv_to_snowflake("sc_project/source_organization.csv", "SOURCE_ORGANIZATION")

conn.close()