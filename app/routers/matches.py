from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Resume, Job
from app.schemas import MatchResult
from app.similarity import compute_similarity_with_cache

router = APIRouter(prefix="/matches", tags=["matches"])


@router.get("/{resume_id}", response_model=List[MatchResult])
def get_matches(resume_id: int, db: Session = Depends(get_db)):
    """
    Get top-3 job matches for a resume based on TF-IDF cosine similarity.
    Returns a list of matches sorted by similarity score (descending).
    """
    # Get resume
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    # Get all jobs
    jobs = db.query(Job).all()
    if not jobs:
        return []
    
    # Prepare job data: (job_id, description)
    job_data = [(job.id, job.description) for job in jobs]
    
    # Compute similarity with caching
    similarity_results = compute_similarity_with_cache(resume.text, job_data)
    
    # Get top 3 matches
    top_matches = similarity_results[:3]
    
    # Build response with job details
    matches = []
    for job_id, score in top_matches:
        job = next(j for j in jobs if j.id == job_id)
        matches.append(MatchResult(
            job_id=job_id,
            title=job.title,
            score=round(score, 4)
        ))
    
    return matches

