import re
import json
from pathlib import Path
from typing import Dict, List, Any
import PyPDF2
from docx import Document

class ResumeParser:
    def __init__(self):
        self.email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
        self.phone_pattern = re.compile(r'(\+\d{1,3}[-.]?)?\(?\d{3}\)?[-.]?\d{3}[-.]?\d{4}')
        self.linkedin_pattern = re.compile(r'linkedin\.com/in/[\w-]+')
        self.github_pattern = re.compile(r'github\.com/[\w-]+')
        
    def extract_text(self, file_path: str) -> str:
        """Extract text from PDF or DOCX file"""
        file_path = Path(file_path)
        
        if file_path.suffix.lower() == '.pdf':
            return self._extract_from_pdf(file_path)
        elif file_path.suffix.lower() == '.docx':
            return self._extract_from_docx(file_path)
        else:
            raise ValueError("Unsupported file format")
    
    def _extract_from_pdf(self, file_path: Path) -> str:
        """Extract text from PDF file"""
        text = ""
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text
    
    def _extract_from_docx(self, file_path: Path) -> str:
        """Extract text from DOCX file"""
        doc = Document(file_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    
    def parse_resume(self, text: str) -> Dict[str, Any]:
        """Parse resume text and extract structured information"""
        parsed_data = {
            "name": self._extract_name(text),
            "email": self._extract_email(text),
            "phone": self._extract_phone(text),
            "location": self._extract_location(text),
            "linkedin": self._extract_linkedin(text),
            "github": self._extract_github(text),
            "website": self._extract_website(text),
            "summary": self._extract_summary(text),
            "core_skills": self._extract_skills(text),
            "soft_skills": self._extract_soft_skills(text),
            "work_experience": self._extract_work_experience(text),
            "education": self._extract_education(text),
            "projects": self._extract_projects(text),
            "certifications": self._extract_certifications(text),
            "languages": self._extract_languages(text)
        }
        
        return parsed_data
    
    def _extract_name(self, text: str) -> str:
        """Extract name from resume text"""
        lines = text.split('\n')
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            if len(line) > 2 and len(line.split()) <= 4:
                if not any(keyword in line.lower() for keyword in ['email', 'phone', 'address', 'linkedin', 'github']):
                    return line
        return ""
    
    def _extract_email(self, text: str) -> str:
        """Extract email from resume text"""
        matches = self.email_pattern.findall(text)
        return matches[0] if matches else ""
    
    def _extract_phone(self, text: str) -> str:
        """Extract phone number from resume text"""
        matches = self.phone_pattern.findall(text)
        return matches[0] if matches else ""
    
    def _extract_location(self, text: str) -> str:
        """Extract location from resume text"""
        location_keywords = ['address', 'location', 'city', 'state']
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in location_keywords):
                if ':' in line:
                    return line.split(':', 1)[1].strip()
                elif i + 1 < len(lines):
                    return lines[i + 1].strip()
        return ""
    
    def _extract_linkedin(self, text: str) -> str:
        """Extract LinkedIn profile from resume text"""
        matches = self.linkedin_pattern.findall(text)
        return f"https://{matches[0]}" if matches else ""
    
    def _extract_github(self, text: str) -> str:
        """Extract GitHub profile from resume text"""
        matches = self.github_pattern.findall(text)
        return f"https://{matches[0]}" if matches else ""
    
    def _extract_website(self, text: str) -> str:
        """Extract personal website from resume text"""
        website_pattern = re.compile(r'https?://[\w.-]+\.\w+')
        matches = website_pattern.findall(text)
        # Filter out LinkedIn and GitHub URLs
        for match in matches:
            if 'linkedin.com' not in match and 'github.com' not in match:
                return match
        return ""
    
    def _extract_summary(self, text: str) -> str:
        """Extract professional summary from resume text"""
        summary_keywords = ['summary', 'objective', 'profile', 'about']
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in summary_keywords):
                summary_lines = []
                for j in range(i + 1, min(i + 6, len(lines))):
                    if lines[j].strip() and not lines[j].isupper():
                        summary_lines.append(lines[j].strip())
                    else:
                        break
                return ' '.join(summary_lines)
        return ""
    
    def _extract_skills(self, text: str) -> List[str]:
        """Extract technical skills from resume text"""
        tech_skills = [
            'python', 'java', 'javascript', 'typescript', 'react', 'angular', 'vue',
            'nodejs', 'express', 'django', 'flask', 'fastapi', 'spring boot',
            'html', 'css', 'scss', 'sass', 'bootstrap', 'tailwind',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes',
            'git', 'github', 'gitlab', 'jenkins', 'ci/cd',
            'machine learning', 'ai', 'data science', 'pandas', 'numpy',
            'tensorflow', 'pytorch', 'scikit-learn'
        ]
        
        found_skills = []
        text_lower = text.lower()
        
        for skill in tech_skills:
            if skill in text_lower:
                found_skills.append(skill.title())
        
        return list(set(found_skills))
    
    def _extract_soft_skills(self, text: str) -> List[str]:
        """Extract soft skills from resume text"""
        soft_skills = [
            'leadership', 'communication', 'teamwork', 'problem solving',
            'analytical', 'creative', 'adaptable', 'organized',
            'detail-oriented', 'self-motivated', 'collaborative'
        ]
        
        found_skills = []
        text_lower = text.lower()
        
        for skill in soft_skills:
            if skill in text_lower:
                found_skills.append(skill.title())
        
        return list(set(found_skills))
    
    def _extract_work_experience(self, text: str) -> List[Dict[str, str]]:
        """Extract work experience from resume text"""
        experience_keywords = ['experience', 'employment', 'work history', 'professional experience']
        lines = text.split('\n')
        experiences = []
        
        in_experience_section = False
        current_job = {}
        
        for line in lines:
            line = line.strip()
            if any(keyword in line.lower() for keyword in experience_keywords):
                in_experience_section = True
                continue
            
            if in_experience_section and line:
                # Simple heuristic to detect job entries
                if len(line.split()) <= 6 and not line.startswith('•'):
                    if current_job:
                        experiences.append(current_job)
                    current_job = {"title": line, "description": ""}
                elif current_job and line.startswith('•'):
                    current_job["description"] += line + " "
        
        if current_job:
            experiences.append(current_job)
        
        return experiences[:3]  # Limit to 3 most recent
    
    def _extract_education(self, text: str) -> List[Dict[str, str]]:
        """Extract education from resume text"""
        education_keywords = ['education', 'academic', 'degree', 'university', 'college']
        lines = text.split('\n')
        education = []
        
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in education_keywords):
                # Look for degree information in next few lines
                for j in range(i + 1, min(i + 4, len(lines))):
                    if lines[j].strip():
                        education.append({
                            "degree": lines[j].strip(),
                            "institution": "",
                            "year": ""
                        })
                        break
                break
        
        return education
    
    def _extract_projects(self, text: str) -> List[Dict[str, str]]:
        """Extract projects from resume text"""
        project_keywords = ['projects', 'personal projects', 'portfolio']
        lines = text.split('\n')
        projects = []
        
        in_project_section = False
        
        for line in lines:
            line = line.strip()
            if any(keyword in line.lower() for keyword in project_keywords):
                in_project_section = True
                continue
            
            if in_project_section and line and not line.startswith('•'):
                projects.append({
                    "name": line,
                    "description": "",
                    "technologies": ""
                })
                if len(projects) >= 3:  # Limit to 3 projects
                    break
        
        return projects
    
    def _extract_certifications(self, text: str) -> List[str]:
        """Extract certifications from resume text"""
        cert_keywords = ['certification', 'certificate', 'certified']
        certifications = []
        
        for line in text.split('\n'):
            if any(keyword in line.lower() for keyword in cert_keywords):
                certifications.append(line.strip())
        
        return certifications
    
    def _extract_languages(self, text: str) -> List[str]:
        """Extract languages from resume text"""
        languages = ['english', 'spanish', 'french', 'german', 'chinese', 'japanese', 'korean']
        found_languages = []
        
        text_lower = text.lower()
        for lang in languages:
            if lang in text_lower:
                found_languages.append(lang.title())
        
        return list(set(found_languages))