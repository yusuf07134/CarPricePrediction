# 🚗 Used Car Price Prediction System

## Project Overview

A machine learning-based application designed to predict
used car prices based on vehicle characteristics.

The project combines PostgreSQL, Python, data analysis,
machine learning, and an interactive Streamlit web interface.

## Technologies Used

- Python
- PostgreSQL
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Docker
- Docker Compose
- Linux (Ubuntu)

## Dataset

- Original records: 4,340
- Duplicate records removed: 763
- Cleaned records: 3,577
- Unique vehicle names: 1,491
- Missing values after cleaning: 0

## Project Features

- PostgreSQL database integration
- Exploratory data analysis
- Data cleaning and preprocessing
- Data visualization
- Machine learning model training
- Hyperparameter optimization
- Command-line price prediction
- Interactive web application
- Docker-based application deployment
- Multi-container architecture with Docker Compose
- Automatic PostgreSQL database initialization
- Automatic dataset import
- Automatic machine learning model training
- Environment variable-based database configuration

## Machine Learning Models

| Model | MAE | Test R² |
|---|---:|---:|
| Linear Regression | 212414.78 | 0.3961 |
| Random Forest | 150088.47 | 0.5155 |
| Optimized Extra Trees | 134516.00 | 0.5755 |

The Extra Trees model was selected based on its
cross-validation performance.

Best cross-validation R² score: 0.6344

## Data Visualization

The project includes six visualizations:

- Car price distribution
- Production year vs. selling price
- Mileage vs. selling price
- Fuel type vs. selling price
- Transmission type vs. selling price
- Correlation matrix

## Project Structure

| File | Description |
|---|---|
| database.py | PostgreSQL database connection |
| data_analysis.py | Exploratory data analysis |
| data_cleaning.py | Data cleaning and preprocessing |
| data_visualization.py | Statistical visualizations |
| model_training.py | Initial machine learning models |
| model_optimization.py | Hyperparameter optimization |
| price_prediction.py | Command-line prediction |
| app.py | Streamlit web application |
| requirements.txt | Python dependencies |
| Dockerfile | Application container configuration |
| docker-compose.yml | PostgreSQL and application orchestration |
| .dockerignore | Docker build exclusions |
| .env.example | Environment variable template |
| start.sh | Automatic model training and application startup |
| init-db/01-init.sql | Automatic database initialization |
| init-db/cars.csv | Dataset for automatic database import |
## Running with Docker (Recommended)

### Prerequisites

- Docker Engine or Docker Desktop
- Docker Compose
- Git

### Step 1: Configure Environment Variables

Create a `.env` file by copying `.env.example`.

On Linux:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Open the `.env` file and replace the example password
with your own PostgreSQL password.

### Step 2: Build and Start the Containers

```bash
docker compose up -d --build
```

Docker automatically:

- Creates the PostgreSQL container.
- Creates the application container.
- Initializes the database on the first startup.
- Imports 4,340 vehicle records.
- Loads and cleans the dataset.
- Trains and optimizes the machine learning model if missing.
- Starts the Streamlit web application.

The first startup may take several minutes because
the machine learning model is trained automatically.

### Step 3: Access the Application

Open the following address in your browser:

http://localhost:8501

### Step 4: Check Running Containers

```bash
docker compose ps
```

### Step 5: View Application Logs

```bash
docker compose logs -f app
```

### Step 6: Stop the Application

```bash
docker compose down
```

The PostgreSQL data is preserved using a Docker volume.

## Docker Architecture

The project consists of two Docker containers:

- car_price_postgres: PostgreSQL 17 database server.
- car_price_app: Python, machine learning and Streamlit application.

The containers communicate through the Docker Compose network.

The application uses port 8501, while PostgreSQL is
accessible from the host through port 5433.

Database credentials are configured using environment
variables and are not stored directly in the source code.

## Manual Installation (Alternative)

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```
### PostgreSQL Database Setup

1. Install PostgreSQL and pgAdmin.
2. Create a database named `car_price_db`.
3. Open the Query Tool in pgAdmin.
4. Execute the SQL statements in `database_setup.sql`.
5. Import `cars.csv` into the `cars` table.
6. Select CSV format and enable the Header option.
7. Verify the database connection:

```bash
python database.py
```

Enter your PostgreSQL password when prompted.

Expected number of records: 4,340.

The model optimization process retrieves and cleans
vehicle records directly from the PostgreSQL database.

The Docker configuration automates database initialization,
model training and application startup.

### Running the Project

Generate the visualizations:

```bash
python data_visualization.py
```

Train and optimize the machine learning model:

```bash
python model_optimization.py
```

Run the web application:

```bash
python -m streamlit run app.py
```

## Limitations

The predicted prices are estimates based on historical
data and may differ from actual market prices.

Predictions are expressed in the original dataset currency.

## Future Improvements

- Larger and more recent datasets
- Additional vehicle characteristics
- Advanced machine learning algorithms
- Improved prediction performance
- Cloud deployment

## Dataset Source and License

- Dataset: Vehicle Dataset
- Author: Nehal Birla and collaborators
- Platform: Kaggle
- Source: https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho

### Data License

The original database is licensed under the Open Database
License (ODbL) v1.0, and its contents under the Database
Contents License (DbCL) v1.0.

- ODbL: https://opendatacommons.org/licenses/odbl/1-0/
- DbCL: https://opendatacommons.org/licenses/dbcl/1-0/

The cleaned dataset is derived from the original dataset
and is distributed under the same applicable data licenses.

### Dataset Modifications

The original dataset contains 4,340 records.
After data cleaning, 3,577 records remain.

The dataset is used for educational purposes and
machine learning-based vehicle price prediction.