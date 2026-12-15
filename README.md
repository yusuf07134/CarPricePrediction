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

## Installation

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
- Source: https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset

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