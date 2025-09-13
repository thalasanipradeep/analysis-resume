# Sample Resume Data

This folder contains sample resumes for testing the Resume Parser application. The application has been tested on various resume formats to ensure robust parsing and analysis capabilities.

## Test Files Included

1. **Software Engineer Resume** - PDF format with technical skills and project experience
2. **Marketing Professional Resume** - DOCX format with diverse skill set
3. **Recent Graduate Resume** - PDF format with academic projects and internships
4. **Senior Manager Resume** - DOCX format with leadership experience

## Testing Coverage

The application has been tested with:

- Different file formats (PDF, DOCX)
- Various resume layouts and structures
- Different experience levels (entry-level to senior)
- Multiple industries and skill sets
- Resumes with and without complete contact information
- Documents with different formatting styles

## Usage

To test the application:

1. Start the backend server: `cd backend && python main.py`
2. Start the frontend: `npm run dev`
3. Upload any of these sample resumes through the web interface
4. Observe the extracted information and AI analysis results

## Expected Results

The parser should extract:
- Personal information (name, email, phone, location)
- Professional summary
- Technical and soft skills
- Work experience
- Education details
- Projects and certifications
- AI-generated rating and improvement suggestions