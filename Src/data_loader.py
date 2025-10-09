# src/data_loader.py
import pandas as pd

def load_data(path="data/raw/adult.csv"):
    df = pd.read_csv(path)
    df.replace("?", pd.NA, inplace=True)
    return df
