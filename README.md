CS3AM – Predicting Air Quality Levels Using Machine Learning and Deep Learning

This project analyses environmental and pollutant data to predict air quality levels (Good, Moderate, Poor, Hazardous) using both Machine Learning (Random Forest) and Deep Learning (Neural Networks) models.

Project Structure
CS3AM_AirQuality_Project/
│
├── data/
│   ├── raw/
│   │   └── air-quality-and-pollution-assessment.zip
│   └── processed/
│       └── updated_pollution_dataset.csv
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_ml_baseline.ipynb
│   └── 04_deep_learning.ipynb
│
├── report/
│   └── CS3AM_Group_Assignment_Report_Oleg.docx
│
└── requirements.txt

Setup Instructions
1. Create a Virtual Environment
python -m venv venv


Activate it:

# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

2. Install Dependencies
pip install -r requirements.txt


This installs:

pandas, numpy, scikit-learn, scipy

tensorflow, keras

matplotlib, seaborn

jupyter, ipykernel

(optional) kaggle for dataset download

3. Dataset Setup
Option A — Use the Included Dataset (Recommended)

No Kaggle setup required.
All notebooks automatically load:

data/processed/updated_pollution_dataset.csv

Option B — Download from Kaggle

If you want to re-download the dataset:

Create a Kaggle account: https://www.kaggle.com

Go to Profile → Account → Create API Token.

Save kaggle.json in:

Windows: C:\Users\<username>\.kaggle\

Mac/Linux: ~/.kaggle/

Then run:

!kaggle datasets download -d mujtabamatin/air-quality-and-pollution-assessment

4. Run the Notebooks
jupyter notebook


Then open in order:

01_eda.ipynb — Exploratory Data Analysis

02_preprocessing.ipynb — Data cleaning and encoding

03_ml_baseline.ipynb — Random Forest model

04_deep_learning.ipynb — Neural network model
