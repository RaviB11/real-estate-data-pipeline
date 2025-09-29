import flask
from flask import Flask, jsonify
import pandas as pd
import numpy as np
from faker import Faker
import random

app = Flask(__name__)
fake = Faker()

# --- Configuration ---
NUM_PROPERTIES = 200
# Ensure flask is installed: pip install Flask

def create_mock_data():
    """Generates a DataFrame of mock real estate data."""
    print("Generating mock property data...")
    addresses = [fake.address().replace('\n', ', ') for _ in range(NUM_PROPERTIES)]
    data = {
        'property_id': [f'PROP{1001 + i}' for i in range(NUM_PROPERTIES)],
        'address_full': addresses,
        'city': [addr.split(',')[-2].strip() for addr in addresses],
        'state': [addr.split(' ')[-2] for addr in addresses],
        'zip_code': [addr.split(' ')[-1] for addr in addresses],
        'latitude': [fake.latitude() for _ in range(NUM_PROPERTIES)],
        'longitude': [fake.longitude() for _ in range(NUM_PROPERTIES)],
        'property_type': [random.choice(['Single Family', 'Condo', 'Townhouse', 'Multi-Family', None]) for _ in range(NUM_PROPERTIES)],
        'year_built': [random.randint(1950, 2022) if random.random() > 0.1 else np.nan for _ in range(NUM_PROPERTIES)],
        'bedrooms': [random.randint(1, 5) for _ in range(NUM_PROPERTIES)],
        'bathrooms': [random.uniform(1, 4) for _ in range(NUM_PROPERTIES)],
        'square_footage': [random.randint(800, 4500) if random.random() > 0.05 else -1 for _ in range(NUM_PROPERTIES)],
        'list_price': [random.randint(200000, 1500000) for _ in range(NUM_PROPERTIES)],
        'last_sold_date': [fake.date_between(start_date='-10y', end_date='today') if random.random() > 0.2 else None for _ in range(NUM_PROPERTIES)],
        'status': [random.choice(['For Sale', 'Sold', 'Pending', 'FOR_SALE']) for _ in range(NUM_PROPERTIES)],
    }
    df = pd.DataFrame(data)
    print(f"Generated {len(df)} records.")
    return df

MOCK_DATA = create_mock_data()

@app.route('/properties', methods=['GET'])
def get_properties():
    """API endpoint to get all properties."""
    # Convert DataFrame to a list of dictionaries for JSON serialization
    records = MOCK_DATA.to_dict(orient='records')
    return jsonify(records)

@app.route('/properties/<string:property_id>', methods=['GET'])
def get_property(property_id):
    """API endpoint to get a single property by its ID."""
    property_data = MOCK_DATA[MOCK_DATA['property_id'] == property_id]
    if property_data.empty:
        return jsonify({'error': 'Property not found'}), 404
    
    record = property_data.to_dict(orient='records')[0]
    return jsonify(record)

if __name__ == '__main__':
    # Running in debug mode is not recommended for production
    # Use a production-ready WSGI server like Gunicorn or Waitress
    print("Starting Flask server...")
    print("Access the data at http://127.0.0.1:5000/properties")
    app.run(debug=True)
