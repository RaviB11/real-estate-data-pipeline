import pandas as pd
import numpy as np
import requests
import sqlite3
from sqlalchemy import create_engine
import logging
from datetime import datetime

# --- Configuration ---
API_URL = "http://127.0.0.1:5000/properties"
DB_FILE = "real_estate_data.db"
TABLE_NAME = "properties"
LOG_FILE = "etl_log.txt"

# --- Setup Logging ---
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def extract_data(url):
    """Extracts data from the mock REST API."""
    logging.info(f"Starting data extraction from {url}")
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)
        data = response.json()
        logging.info(f"Successfully extracted {len(data)} records.")
        return pd.DataFrame(data)
    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to extract data: {e}")
        return None

def transform_data(df):
    """Transforms and cleans the extracted real estate data."""
    if df is None or df.empty:
        logging.warning("Input DataFrame is empty. Skipping transformation.")
        return pd.DataFrame() # Return empty DataFrame to avoid errors downstream

    logging.info("Starting data transformation and validation...")
    
    # 1. Handle Missing Values
    # Fill missing property_type with 'Unknown'
    df['property_type'].fillna('Unknown', inplace=True)
    # For year_built, fill with the median year
    median_year = df['year_built'].median()
    df['year_built'].fillna(median_year, inplace=True)

    # 2. Correct Data Types
    df['year_built'] = df['year_built'].astype(int)
    df['bathrooms'] = df['bathrooms'].round(1) # Round bathrooms to one decimal place

    # 3. Standardize Categorical Data
    # Standardize the 'status' column
    status_mapping = {'For Sale': 'Active', 'FOR_SALE': 'Active', 'Sold': 'Sold', 'Pending': 'Pending'}
    df['status'] = df['status'].replace(status_mapping)

    # 4. Handle Invalid Data
    # Replace invalid square_footage values (-1) with the mean
    valid_sqft = df[df['square_footage'] > 0]['square_footage']
    mean_sqft = valid_sqft.mean()
    df['square_footage'] = df['square_footage'].apply(lambda x: mean_sqft if x <= 0 else x).astype(int)

    # 5. Feature Engineering: Create new columns
    # Calculate property age
    current_year = datetime.now().year
    df['property_age'] = current_year - df['year_built']
    
    # Calculate price per square foot
    df['price_per_sqft'] = (df['list_price'] / df['square_footage']).round(2)

    # 6. Data Validation
    # Ensure critical columns have no nulls after cleaning
    critical_columns = ['property_id', 'address_full', 'list_price']
    initial_rows = len(df)
    df.dropna(subset=critical_columns, inplace=True)
    if len(df) < initial_rows:
        rows_dropped = initial_rows - len(df)
        logging.warning(f"Dropped {rows_dropped} rows due to missing critical information.")

    # Validation check: list_price should be positive
    df = df[df['list_price'] > 0]
    
    # Validation check: bedrooms and bathrooms should be positive
    df = df[(df['bedrooms'] > 0) & (df['bathrooms'] > 0)]

    # 7. Final Column Selection and Renaming
    column_mapping = {
        'property_id': 'PropertyID',
        'address_full': 'FullAddress',
        'city': 'City',
        'state': 'State',
        'zip_code': 'ZipCode',
        'property_type': 'PropertyType',
        'year_built': 'YearBuilt',
        'bedrooms': 'Bedrooms',
        'bathrooms': 'Bathrooms',
        'square_footage': 'SquareFootage',
        'list_price': 'ListPrice',
        'status': 'Status',
        'property_age': 'PropertyAge',
        'price_per_sqft': 'PricePerSqFt'
    }
    df = df[column_mapping.keys()].rename(columns=column_mapping)

    logging.info(f"Transformation complete. Final DataFrame has {len(df)} rows.")
    return df

def validate_data(df):
    """Performs final validation checks before loading."""
    # We can add more complex validation logic here.
    # For this simulation, we'll calculate a simple accuracy score.
    total_records = len(df)
    if total_records == 0:
        return 0.0

    # Example validation: No negative prices or ages
    invalid_records = df[(df['ListPrice'] <= 0) | (df['PropertyAge'] < 0)].shape[0]
    
    accuracy = ((total_records - invalid_records) / total_records) * 100
    logging.info(f"Data validation accuracy: {accuracy:.2f}%")
    return accuracy

def load_data(df, db_file, table_name):
    """Loads the transformed data into a SQLite database."""
    if df.empty:
        logging.warning("DataFrame is empty. No data to load.")
        return

    logging.info(f"Starting to load data into {table_name} in {db_file}...")
    try:
        # Using SQLAlchemy for better compatibility with different SQL dialects
        engine = create_engine(f'sqlite:///{db_file}')
        # 'if_exists='replace'' will drop the table first and then recreate it.
        # Use 'append' if you want to add to an existing table.
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        logging.info("Data loaded successfully.")
    except Exception as e:
        logging.error(f"Failed to load data into database: {e}")

def main():
    """Main function to run the ETL pipeline."""
    logging.info("--- Starting ETL Pipeline ---")
    
    # Extract
    source_df = extract_data(API_URL)
    
    # Transform and Validate
    if source_df is not None:
        transformed_df = transform_data(source_df.copy())
        
        # Final validation step
        validation_accuracy = validate_data(transformed_df)
        
        if validation_accuracy > 99.0: # Set a quality gate
            # Load
            load_data(transformed_df, DB_FILE, TABLE_NAME)
        else:
            logging.error(f"Data quality check failed with accuracy {validation_accuracy}%. Halting load process.")
    else:
        logging.error("ETL process halted due to extraction failure.")

    logging.info("--- ETL Pipeline Finished ---")

if __name__ == '__main__':
    main()
