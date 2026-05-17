from fileinput import filename
import os
from os import path
import uuid
import pandas as pd

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from src.pipeline.inference import run_evaluation

app = FastAPI(
    title="Customer support QA evaluator",
    version="1.0"
)

# endpoints

@app.get("/helalth")
def health_check():
    return {
        "status" : "UP",
        "server": "QA evaluator app"
    }

@app.post("/evaluate-file")
async def evaluate_file(file: UploadFile = File(...)):
    
    # validation file types
    allowed_ext = [".csv", ".xlsx"]

    file_extension = os.path.splitext(file.filename)[1].lower()
    
    if file_extension not in allowed_ext:
        return {
            "Error" : "File type not allowed. Please upload csv or excel"
        }
    
    # unique id for file
    unique_id = uuid.uuid4()
    input_path = f"data/input_{unique_id}{file_extension}"
    output_path = f"data/output_{unique_id}.xlsx"

    # save uploaded file
    with open(input_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # load datafame
    if file_extension == ".csv":
        df = pd.read_csv(input_path)
    elif file_extension == ".xlsx":
        df = pd.read_excel(input_path)

    # run pipeline
    output_df = run_evaluation(df)
    output_df.to_excel(output_path, index=False)

    return FileResponse (
        path = output_path,
        filename = "qa_output.xlsx",
        media_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )