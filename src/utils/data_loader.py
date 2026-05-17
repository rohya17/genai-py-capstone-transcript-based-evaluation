# imports
import os
import pandas as pd

def load_transcripts(file_path="data/transcripts.xlsx"):

    if not os.path.exists(file_path):
        raise ValueError(f"Invalid file path '{file_path}', file not found.")
    
    df = pd.read_excel(file_path)

    print(f"-> {file_path} loaded as dataframe.")
    return df

# test code
load_transcripts() 