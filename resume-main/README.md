# AI Resume Parser & Analyzer

A full-stack application that uses AI to parse, analyze, and provide improvement suggestions for resumes. Built with React frontend and FastAPI backend, powered by Google's Gemini AI for intelligent analysis.

## Features

### 🎯 Core Functionality
- **Resume Upload & Parsing**: Support for PDF and DOCX formats
- **Comprehensive Data Extraction**: Extracts personal info, skills, experience, education, projects, and more
- **AI-Powered Analysis**: Uses Gemini AI to rate resumes and provide improvement suggestions
- **Historical Data**: View all previously uploaded resumes in an organized table
- **Detailed Modal Views**: Click to see complete analysis of any uploaded resume

### 🤖 AI Analysis
- **Resume Rating**: 0-10 score based on content completeness and quality
- **Improvement Areas**: Specific, actionable feedback for resume enhancement
- **Upskill Suggestions**: Personalized recommendations for skill development
- **Industry-Relevant Insights**: Tailored advice based on extracted information

### 💾 Data Management
- **SQLite Database**: Persistent storage of all resume data
- **Complete Information Preservation**: No data loss during parsing
- **Structured Storage**: Organized JSON storage for complex data types

### 🎨 User Interface
- **Modern, Responsive Design**: Clean interface that works on all devices
- **Drag & Drop Upload**: Intuitive file upload with visual feedback
- **Tabbed Navigation**: Separate views for upload and history
- **Real-time Analysis**: Live feedback during processing

## Tech Stack

- **Frontend**: React 18, TypeScript, Tailwind CSS, Lucide Icons
- **Backend**: FastAPI, Python 3.9+
- **Database**: SQLite with SQLAlchemy ORM
- **AI**: Google Gemini Pro API
- **File Processing**: PyPDF2, python-docx
- **Authentication**: Built-in session management

## Installation & Setup

### Prerequisites
- Node.js 16+ and npm
- Python 3.9+
- Google Gemini API key (free tier available)

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**:
   ```bash
   cp .env.example .env
   # Add your Gemini API key to .env file
   GEMINI_API_KEY=your_actual_api_key_here
   ```

5. **Start the server**:
   ```bash
   python main.py
   ```
   The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Install dependencies**:
   ```bash
   npm install
   ```

2. **Start development server**:
   ```bash
   npm run dev
   ```
   The application will be available at `http://localhost:5173`

## API Endpoints

### `POST /api/upload-resume`
Upload and analyze a resume file
- **Input**: Form data with file
- **Output**: Complete resume analysis with extracted data
- **Supported formats**: PDF, DOCX

### `GET /api/resumes`
Retrieve all uploaded resumes (summary view)
- **Output**: Array of resume summaries with basic info

### `GET /api/resumes/{id}`
Get detailed information for a specific resume
- **Output**: Complete resume data with AI analysis

## Sample Data Structure

```json
{
  "id": 1,
  "filename": "john_doe_resume.pdf",
  "name": "John Doe",
  "email": "john.doe@email.com",
  "phone": "+1-555-0123",
  "location": "San Francisco, CA",
  "linkedin": "https://linkedin.com/in/johndoe",
  "github": "https://github.com/johndoe",
  "core_skills": ["Python", "React", "Machine Learning"],
  "soft_skills": ["Leadership", "Communication", "Problem Solving"],
  "work_experience": [
    {
      "title": "Senior Software Engineer at TechCorp",
      "description": "Led development of ML-powered features..."
    }
  ],
  "resume_rating": 8.5,
  "improvement_areas": "Consider adding quantified achievements...",
  "upskill_suggestions": "Learn Docker and Kubernetes for containerization..."
}
```

## Architecture

### Data Flow
1. **File Upload**: User uploads resume through React interface
2. **Text Extraction**: Backend extracts text using PyPDF2/python-docx
3. **Information Parsing**: Custom parser extracts structured data
4. **AI Analysis**: Gemini API analyzes content and provides insights
5. **Database Storage**: All data stored in SQLite with JSON fields
6. **Frontend Display**: React components render analysis results

### Key Components

#### Backend (`backend/`)
- `main.py`: FastAPI application with CORS and endpoints
- `database/models.py`: SQLAlchemy models for resume data
- `services/resume_parser.py`: Text extraction and parsing logic
- `services/llm_analyzer.py`: Gemini AI integration
- `schemas/resume_schema.py`: Pydantic models for API validation

#### Frontend (`src/`)
- `App.tsx`: Main application with tab navigation
- `components/FileUpload.tsx`: Drag & drop file upload interface
- `components/ResumeAnalysis.tsx`: Complete analysis display
- `components/ResumeHistory.tsx`: Historical data table
- `components/ResumeModal.tsx`: Detailed view modal

## Error Handling

- **File Validation**: Type and size checking before upload
- **API Error Handling**: Graceful degradation with user feedback
- **Parsing Fallbacks**: Default values when extraction fails
- **AI Fallback**: Rule-based analysis when Gemini is unavailable

## Testing

### Sample Data
The `sample_data/` folder contains test resumes covering:
- Different file formats (PDF, DOCX)
- Various experience levels (entry-level to senior)
- Multiple industries and skill sets
- Different resume layouts and structures

### Manual Testing
1. Upload sample resumes through the interface
2. Verify data extraction accuracy
3. Check AI analysis quality and relevance
4. Test historical data retrieval and modal views
5. Validate responsive design on different devices

## Performance Considerations

- **File Size Limits**: 10MB maximum upload size
- **Database Indexing**: Optimized queries for resume retrieval
- **Caching**: Browser caching for static assets
- **Error Boundaries**: React error boundaries for graceful failures

## Security Features

- **File Type Validation**: Only PDF and DOCX files accepted
- **CORS Configuration**: Proper cross-origin request handling
- **Input Sanitization**: Safe handling of extracted text
- **API Key Protection**: Environment variable for sensitive data

## Future Enhancements

- **Batch Processing**: Multiple file uploads
- **Resume Templates**: AI-suggested formatting improvements
- **Industry Comparison**: Benchmarking against industry standards
- **Export Features**: PDF reports of analysis results
- **Advanced Analytics**: Trends and insights dashboard

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make changes and add tests
4. Commit with descriptive messages
5. Push and create a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For issues and questions:
1. Check the existing GitHub issues
2. Create a new issue with detailed description
3. Include screenshots and error logs
4. Specify your environment (OS, browser, Python version)

---

**Built with ❤️ using React, FastAPI, and Google Gemini AI**