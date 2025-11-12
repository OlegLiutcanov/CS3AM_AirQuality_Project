import os
import zipfile

# Create raw data folder
os.makedirs("data/raw", exist_ok=True)

# Download dataset using Kaggle API
print("Downloading Air Quality & Pollution dataset from Kaggle...")
os.system('kaggle datasets download -d mujtabamatin/air-quality-and-pollution-assessment -p data/raw')

# Unzip dataset
zip_path = "data/raw/air-quality-and-pollution-assessment.zip"
if os.path.exists(zip_path):
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall("data/raw")
    print("Dataset extracted successfully!")
else:
    print("Zip file not found. Please check Kaggle dataset name.")
