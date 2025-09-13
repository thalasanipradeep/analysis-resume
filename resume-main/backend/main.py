from fastapi import FastAPI, File, UploadFile, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import shutil
from pathlib import Path
import asyncio
from typing import List, Optional
import json

from database.models import Base, Resume, engine, get_db_session
from services.resume_parser import ResumeParser
from services.llm_analyzer import LLMAnalyzer
from schemas.resume_schema import ResumeResponse, ResumeListResponse

app = FastAPI(title="Resume Parser API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize services
resume_parser = ResumeParser()
llm_analyzer = LLMAnalyzer()

# Create uploads directory
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.post("/api/upload-resume", response_model=ResumeResponse)
async def upload_resume(file: UploadFile = File(...)):
    """Upload and analyze a resume"""
    try:
        # Validate file type
        if not file.filename.lower().endswith(('.pdf', '.docx')):
            raise HTTPException(status_code=400, detail="Only PDF and DOCX files are supported")
        
        # Save uploaded file
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Extract text from resume
        extracted_text = resume_parser.extract_text(str(file_path))
        
        # Parse resume information
        parsed_data = resume_parser.parse_resume(extracted_text)
        
        # Analyze with LLM
        analysis = await llm_analyzer.analyze_resume(extracted_text, parsed_data)
        
        # Combine parsed data with analysis
        resume_data = {
            **parsed_data,
            **analysis,
            "filename": file.filename,
            "file_path": str(file_path)
        }
        
        # Save to database
        db = next(get_db_session())
        db_resume = Resume(**resume_data)
        db.add(db_resume)
        db.commit()
        db.refresh(db_resume)
        db.close()
        
        # Clean up file
        os.remove(file_path)
        
        return ResumeResponse(**resume_data, id=db_resume.id)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing resume: {str(e)}")

@app.get("/api/resumes", response_model=List[ResumeListResponse])
async def get_all_resumes():
    """Get all uploaded resumes"""
    try:
        db = next(get_db_session())
        resumes = db.query(Resume).order_by(Resume.created_at.desc()).all()
        db.close()
        
        return [ResumeListResponse(
            id=resume.id,
            filename=resume.filename,
            name=resume.name,
            email=resume.email,
            phone=resume.phone,
            resume_rating=resume.resume_rating,
            created_at=resume.created_at
        ) for resume in resumes]
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving resumes: {str(e)}")

@app.get("/api/resumes/{resume_id}", response_model=ResumeResponse)
async def get_resume_details(resume_id: int):
    """Get detailed resume information"""
    try:
        db = next(get_db_session())
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        db.close()
        
        if not resume:
            raise HTTPException(status_code=404, detail="Resume not found")
        
        return ResumeResponse(
            id=resume.id,
            filename=resume.filename,
            name=resume.name,
            email=resume.email,
            phone=resume.phone,
            location=resume.location,
            linkedin=resume.linkedin,
            github=resume.github,
            website=resume.website,
            summary=resume.summary,
            core_skills=json.loads(resume.core_skills) if resume.core_skills else [],
            soft_skills=json.loads(resume.soft_skills) if resume.soft_skills else [],
            work_experience=json.loads(resume.work_experience) if resume.work_experience else [],
            education=json.loads(resume.education) if resume.education else [],
            projects=json.loads(resume.projects) if resume.projects else [],
            certifications=json.loads(resume.certifications) if resume.certifications else [],
            languages=json.loads(resume.languages) if resume.languages else [],
            resume_rating=resume.resume_rating,
            improvement_areas=resume.improvement_areas,
            upskill_suggestions=resume.upskill_suggestions,
            created_at=resume.created_at
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving resume: {str(e)}")

@app.get("/")
async def root():
    return {"message": "Resume Parser API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)