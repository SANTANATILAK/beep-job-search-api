from fastapi import FastAPI
from jobfeed.feed import load, search
from pathlib import Path

app = FastAPI(title="Fresher Job Search API")

DATA_PATH = Path(__file__).parent / "data" / "jobs.json"
jobs = load(DATA_PATH)


@app.get("/")
def home():
    return {"message": "Job Search API is running"}


@app.get("/jobs")
def get_jobs(
    city: str = None,
    q: str = None,
    fresher_only: bool = True
):
    return search(jobs, city, q, fresher_only)