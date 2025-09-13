import React from 'react';
import { X } from 'lucide-react';
import { ResumeAnalysis } from './ResumeAnalysis';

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

interface ResumeModalProps {
  resumeData: ResumeData;
  onClose: () => void;
}

export const ResumeModal: React.FC<ResumeModalProps> = ({ resumeData, onClose }) => {
  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-lg shadow-xl max-w-6xl w-full max-h-[90vh] overflow-hidden">
        {/* Modal Header */}
        <div className="flex items-center justify-between p-6 border-b border-gray-200 bg-gray-50">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">Resume Details</h2>
            <p className="text-gray-600 mt-1">
              {resumeData.name || 'Unknown'} - {resumeData.filename}
            </p>
          </div>
          <button
            onClick={onClose}
            className="p-2 hover:bg-gray-200 rounded-lg transition-colors"
          >
            <X className="w-6 h-6 text-gray-500" />
          </button>
        </div>

        {/* Modal Content */}
        <div className="p-6 overflow-y-auto max-h-[calc(90vh-80px)]">
          <ResumeAnalysis resumeData={resumeData} />
        </div>

        {/* Modal Footer */}
        <div className="border-t border-gray-200 p-4 bg-gray-50">
          <div className="flex justify-end">
            <button
              onClick={onClose}
              className="px-6 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700 transition-colors"
            >
              Close
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};