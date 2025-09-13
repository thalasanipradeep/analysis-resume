import os
import google.generativeai as genai
from typing import Dict, List, Any
import json
from dotenv import load_dotenv

load_dotenv()

class LLMAnalyzer:
    def __init__(self):
        # Configure Gemini API
        genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))
        self.model = genai.GenerativeModel('gemini-pro')
    
    async def analyze_resume(self, resume_text: str, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze resume using Gemini LLM"""
        try:
            # Create analysis prompt
            prompt = self._create_analysis_prompt(resume_text, parsed_data)
            
            # Generate analysis
            response = self.model.generate_content(prompt)
            
            # Parse response
            analysis = self._parse_analysis_response(response.text)
            
            return analysis
            
        except Exception as e:
            # Fallback analysis if LLM fails
            return self._fallback_analysis(parsed_data)
    
    def _create_analysis_prompt(self, resume_text: str, parsed_data: Dict[str, Any]) -> str:
        """Create a comprehensive analysis prompt for Gemini"""
        prompt = f"""
        Analyze the following resume and provide detailed feedback. 

        Resume Text:
        {resume_text}

        Parsed Data:
        {json.dumps(parsed_data, indent=2)}

        Please provide analysis in the following JSON format:
        {{
            "resume_rating": <float between 0-10>,
            "improvement_areas": "<detailed improvement suggestions>",
            "upskill_suggestions": "<specific skills to learn with reasons>"
        }}

        Focus on:
        1. Resume rating (0-10): Consider formatting, content completeness, relevance, and impact
        2. Improvement areas: Specific actionable feedback on content, structure, keywords, achievements quantification
        3. Upskill suggestions: Based on current skills and industry trends, suggest 3-5 specific skills/technologies to learn

        Make suggestions specific to the candidate's background and career level. Avoid generic advice.
        """
        
        return prompt
    
    def _parse_analysis_response(self, response_text: str) -> Dict[str, Any]:
        """Parse LLM response and extract analysis data"""
        try:
            # Try to extract JSON from response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            
            if json_start != -1 and json_end != -1:
                json_str = response_text[json_start:json_end]
                analysis = json.loads(json_str)
                
                # Validate and clean the response
                return {
                    "resume_rating": float(analysis.get("resume_rating", 5.0)),
                    "improvement_areas": str(analysis.get("improvement_areas", "No specific improvements identified.")),
                    "upskill_suggestions": str(analysis.get("upskill_suggestions", "Continue learning relevant technologies in your field."))
                }
            else:
                # If no JSON found, parse as text
                return self._parse_text_response(response_text)
                
        except Exception as e:
            return {
                "resume_rating": 6.0,
                "improvement_areas": "Unable to analyze resume automatically. Consider reviewing content structure and keyword optimization.",
                "upskill_suggestions": "Focus on learning in-demand technologies in your field."
            }
    
    def _parse_text_response(self, response_text: str) -> Dict[str, Any]:
        """Parse text response when JSON parsing fails"""
        rating = 6.0
        improvement_areas = "Review resume content and structure for better impact."
        upskill_suggestions = "Learn trending technologies in your field."
        
        # Simple text parsing for rating
        if "rating" in response_text.lower():
            import re
            rating_match = re.search(r'rating[:\s]*(\d+\.?\d*)', response_text.lower())
            if rating_match:
                rating = float(rating_match.group(1))
        
        # Extract improvement areas
        if "improvement" in response_text.lower():
            lines = response_text.split('\n')
            for i, line in enumerate(lines):
                if "improvement" in line.lower():
                    improvement_lines = []
                    for j in range(i+1, min(i+4, len(lines))):
                        if lines[j].strip():
                            improvement_lines.append(lines[j].strip())
                    if improvement_lines:
                        improvement_areas = " ".join(improvement_lines)
                    break
        
        # Extract upskill suggestions
        if "upskill" in response_text.lower() or "skill" in response_text.lower():
            lines = response_text.split('\n')
            for i, line in enumerate(lines):
                if "upskill" in line.lower() or "learn" in line.lower():
                    upskill_lines = []
                    for j in range(i+1, min(i+4, len(lines))):
                        if lines[j].strip():
                            upskill_lines.append(lines[j].strip())
                    if upskill_lines:
                        upskill_suggestions = " ".join(upskill_lines)
                    break
        
        return {
            "resume_rating": rating,
            "improvement_areas": improvement_areas,
            "upskill_suggestions": upskill_suggestions
        }
    
    def _fallback_analysis(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """Provide fallback analysis when LLM is unavailable"""
        # Calculate basic rating based on completeness
        rating = 5.0
        
        if parsed_data.get("name"):
            rating += 0.5
        if parsed_data.get("email"):
            rating += 0.5
        if parsed_data.get("core_skills") and len(parsed_data["core_skills"]) > 0:
            rating += 1.0
        if parsed_data.get("work_experience") and len(parsed_data["work_experience"]) > 0:
            rating += 1.0
        if parsed_data.get("education") and len(parsed_data["education"]) > 0:
            rating += 1.0
        if parsed_data.get("summary"):
            rating += 1.0
        
        improvement_areas = "Consider adding more quantified achievements, relevant keywords for your industry, and ensuring all sections are complete."
        
        upskill_suggestions = "Based on current market trends, consider learning cloud technologies (AWS/Azure), modern frameworks, and soft skills like leadership and communication."
        
        return {
            "resume_rating": min(rating, 10.0),
            "improvement_areas": improvement_areas,
            "upskill_suggestions": upskill_suggestions
        }