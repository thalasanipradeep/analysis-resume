from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class ResumeResponse(BaseModel):
    id: Optional[int] = None
    filename: str
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    linkedin: Optional[str] = None
    github: Optional[str] = None
    website: Optional[str] = None
    summary: Optional[str] = None
    core_skills: List[str] = []
    soft_skills: List[str] = []
    work_experience: List[Dict[str, str]] = []
    education: List[Dict[str, str]] = []
    projects: List[Dict[str, str]] = []
    certifications: List[str] = []
    languages: List[str] = []
    resume_rating: Optional[float] = None
    improvement_areas: Optional[str] = None
    upskill_suggestions: Optional[str] = None
    created_at: Optional[datetime] = None

class ResumeListResponse(BaseModel):
    id: int
    filename: str
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    resume_rating: Optional[float] = None
    created_at: datetime