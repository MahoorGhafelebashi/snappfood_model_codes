from fastapi import FastAPI
from app.pipeline import run_pipeline

app = FastAPI()

@app.get("/analyze/{vendor_code}")
def analyze(vendor_code: str):
    return run_pipeline(vendor_code)