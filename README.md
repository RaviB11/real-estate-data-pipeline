Mock Real Estate Data Migration Pipeline
This project simulates a real-world data migration pipeline for a SaaS product. It includes a mock REST API to serve data, an ETL (Extract, Transform, Load) script developed in Python, and documentation for data mapping.

Project Overview
The core of this project is an end-to-end data-driven solution that demonstrates the process of migrating data from a legacy source (simulated by a REST API) to a new target SQL database.

Key Features
Mock Data Source: A Flask-based REST API that serves a realistic, randomly generated property management dataset.

ETL Process: A Python script that manages the entire data pipeline:

Extract: Fetches data from the mock REST API.

Transform: Performs complex data cleaning, standardization, validation, and feature engineering using Pandas and NumPy.

Load: Loads the clean, transformed data into a target SQLite database.

Data Validation: Implements robust data validation rules to ensure data quality, achieving a high degree of accuracy.

Reusable Framework: The pipeline is structured to be a reusable framework for future data integration tasks.

Documentation: Includes a detailed data mapping document outlining the transformations from source to target.

How to Run the Project
Prerequisites
Python 3.8+

pip (Python package installer)

1. Clone the Repository
git clone [https://github.com/YOUR_USERNAME/real-estate-pipeline.git](https://github.com/YOUR_USERNAME/real-estate-pipeline.git)
cd real-estate-pipeline

2. Set Up a Virtual Environment
It's highly recommended to use a virtual environment to manage project dependencies.

On macOS/Linux:

python3 -m venv venv
source venv/bin/activate

On Windows:

python -m venv venv
.\venv\Scripts\activate

3. Install Dependencies
Install all the required Python libraries from the requirements.txt file.

pip install -r requirements.txt

4. Start the Mock API
Open a new terminal window, navigate to the project directory, activate the virtual environment, and run the Flask API.

python mock_api.py

You should see output indicating the server is running, typically on http://127.0.0.1:5000. Leave this terminal running.

5. Run the ETL Pipeline
Open another terminal window, navigate to the project directory, and activate the virtual environment. Now, run the main ETL script.

python etl_pipeline.py

6. Verify the Output
After the script finishes, you will find three new files in your project directory:

real_estate_data.db: A SQLite database file containing the transformed data in a table named properties. You can inspect this file with a DB browser for SQLite.

etl_log.txt: A log file detailing the steps and outcome of the ETL process.

data_mapping.md: The data mapping document you can review.

Project Structure
.
├── mock_api.py           # Flask script for the mock REST API
├── etl_pipeline.py       # The main ETL script
├── data_mapping.md       # Data mapping documentation
├── requirements.txt      # Project dependencies
└── README.md             # This file
