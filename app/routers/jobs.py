from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Job
from app.schemas import JobCreate, JobResponse
from app.similarity import clear_cache

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.post("", response_model=JobResponse, status_code=201)
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    """Create a new job posting"""
    db_job = Job(title=job.title, description=job.description)
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    
    # Clear cache when new job is added
    clear_cache()
    
    return db_job


@router.get("", response_model=List[JobResponse])
def get_jobs(db: Session = Depends(get_db)):
    """Get all jobs"""
    jobs = db.query(Job).all()
    return jobs

