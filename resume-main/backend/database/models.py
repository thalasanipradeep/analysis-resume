from sqlalchemy import Column, Integer, String, Float, Text, DateTime, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

DATABASE_URL = "sqlite:///./resumes.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Resume(Base):
    __tablename__ = "resumes"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    name = Column(String)
    email = Column(String)
    phone = Column(String)
    location = Column(String)
    linkedin = Column(String)
    github = Column(String)
    website = Column(String)
    summary = Column(Text)
    core_skills = Column(Text)  # JSON string
    soft_skills = Column(Text)  # JSON string
    work_experience = Column(Text)  # JSON string
    education = Column(Text)  # JSON string
    projects = Column(Text)  # JSON string
    certifications = Column(Text)  # JSON string
    languages = Column(Text)  # JSON string
    resume_rating = Column(Float)
    improvement_areas = Column(Text)
    upskill_suggestions = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

def get_db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()