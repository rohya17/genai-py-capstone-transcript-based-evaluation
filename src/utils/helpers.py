import pandas as pd

def save_dataframe(df, file_path):
    df.to_excel(file_path, index = False)