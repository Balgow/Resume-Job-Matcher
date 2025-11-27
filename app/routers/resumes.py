from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Resume
from app.schemas import ResumeCreate, ResumeResponse

router = APIRouter(prefix="/resumes", tags=["resumes"])


@router.post("", response_model=ResumeResponse, status_code=201)
def create_resume(resume: ResumeCreate, db: Session = Depends(get_db)):
    """Create a new resume entry"""
    db_resume = Resume(candidate_name=resume.candidate_name, text=resume.text)
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)
    return db_resume

