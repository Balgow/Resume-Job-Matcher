from fastapi import FastAPI
from app.database import engine, Base
from app.routers import jobs, resumes, matches

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Candidate-Job Matching Service",
    description="A service for matching candidate resumes with job postings using TF-IDF and cosine similarity",
    version="1.0.0"
)

# Include routers
app.include_router(jobs.router)
app.include_router(resumes.router)
app.include_router(matches.router)


@app.get("/")
def root():
    return {
        "message": "Candidate-Job Matching Service API",
        "docs": "/docs",
        "endpoints": {
            "jobs": {
                "POST /jobs": "Create a new job posting",
                "GET /jobs": "Get all jobs"
            },
            "resumes": {
                "POST /resumes": "Create a new resume"
            },
            "matches": {
                "GET /matches/{resume_id}": "Get top-3 job matches for a resume"
            }
        }
    }

