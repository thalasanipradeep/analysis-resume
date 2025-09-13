import React, { useState } from 'react';
import { FileUpload } from './components/FileUpload';
import { ResumeAnalysis } from './components/ResumeAnalysis';
import { ResumeHistory } from './components/ResumeHistory';
import { ResumeModal } from './components/ResumeModal';
import { FileText, History } from 'lucide-react';

interface ResumeData {
  id?: number;
  filename: string;
  name?: string;
  email?: string;
  phone?: string;
  location?: string;
  linkedin?: string;
  github?: string;
  website?: string;
  summary?: string;
  core_skills: string[];
  soft_skills: string[];
  work_experience: Array<{title: string; description: string}>;
  education: Array<{degree: string; institution: string; year: string}>;
  projects: Array<{name: string; description: string; technologies: string}>;
  certifications: string[];
  languages: string[];
  resume_rating?: number;
  improvement_areas?: string;
  upskill_suggestions?: string;
  created_at?: string;
}

function App() {
  const [activeTab, setActiveTab] = useState<'upload' | 'history'>('upload');
  const [currentResume, setCurrentResume] = useState<ResumeData | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [modalData, setModalData] = useState<ResumeData | null>(null);

  const handleResumeAnalyzed = (resumeData: ResumeData) => {
    setCurrentResume(resumeData);
  };

  const handleShowModal = (resumeData: ResumeData) => {
    setModalData(resumeData);
  };

  const handleCloseModal = () => {
    setModalData(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-indigo-50">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            AI Resume Analyzer
          </h1>
          <p className="text-lg text-gray-600 max-w-2xl mx-auto">
            Upload your resume to get detailed analysis, improvement suggestions, and upskilling recommendations powered by AI
          </p>
        </div>

        {/* Tab Navigation */}
        <div className="flex justify-center mb-8">
          <div className="bg-white rounded-lg p-1 shadow-sm border">
            <button
              onClick={() => setActiveTab('upload')}
              className={`flex items-center px-6 py-3 rounded-md font-medium transition-all duration-200 ${
                activeTab === 'upload'
                  ? 'bg-blue-600 text-white shadow-md'
                  : 'text-gray-600 hover:text-gray-900 hover:bg-gray-50'
              }`}
            >
              <FileText className="w-5 h-5 mr-2" />
              Upload & Analyze
            </button>
            <button
              onClick={() => setActiveTab('history')}
              className={`flex items-center px-6 py-3 rounded-md font-medium transition-all duration-200 ${
                activeTab === 'history'
                  ? 'bg-blue-600 text-white shadow-md'
                  : 'text-gray-600 hover:text-gray-900 hover:bg-gray-50'
              }`}
            >
              <History className="w-5 h-5 mr-2" />
              Resume History
            </button>
          </div>
        </div>

        {/* Tab Content */}
        <div className="max-w-7xl mx-auto">
          {activeTab === 'upload' && (
            <div className="space-y-8">
              <FileUpload
                onResumeAnalyzed={handleResumeAnalyzed}
                isLoading={isLoading}
                setIsLoading={setIsLoading}
              />
              {currentResume && (
                <ResumeAnalysis resumeData={currentResume} />
              )}
            </div>
          )}

          {activeTab === 'history' && (
            <ResumeHistory onShowDetails={handleShowModal} />
          )}
        </div>

        {/* Modal */}
        {modalData && (
          <ResumeModal
            resumeData={modalData}
            onClose={handleCloseModal}
          />
        )}
      </div>
    </div>
  );
}

export default App;