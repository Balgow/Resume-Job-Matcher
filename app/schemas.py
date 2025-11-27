from pydantic import BaseModel
from typing import List, Optional


class JobCreate(BaseModel):
    title: str
    description: str


class JobResponse(BaseModel):
    id: int
    title: str
    description: str

    class Config:
        from_attributes = True


class ResumeCreate(BaseModel):
    candidate_name: str
    text: str


class ResumeResponse(BaseModel):
    id: int
    candidate_name: str
    text: str

    class Config:
        from_attributes = True


class MatchResult(BaseModel):
    job_id: int
    title: str
    score: float

    class Config:
        from_attributes = True

