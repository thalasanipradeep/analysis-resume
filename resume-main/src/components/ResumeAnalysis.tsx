import React from 'react';
import { Star, TrendingUp, Target, User, Mail, Phone, MapPin, Linkedin, Github, Globe } from 'lucide-react';

interface ResumeData {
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
}

interface ResumeAnalysisProps {
  resumeData: ResumeData;
}

export const ResumeAnalysis: React.FC<ResumeAnalysisProps> = ({ resumeData }) => {
  const getRatingColor = (rating?: number) => {
    if (!rating) return 'text-gray-500';
    if (rating >= 8) return 'text-green-600';
    if (rating >= 6) return 'text-yellow-600';
    return 'text-red-600';
  };

  const renderStars = (rating?: number) => {
    const stars = [];
    const fullStars = Math.floor(rating || 0);
    const hasHalfStar = (rating || 0) % 1 >= 0.5;

    for (let i = 0; i < 5; i++) {
      stars.push(
        <Star
          key={i}
          className={`w-5 h-5 ${
            i < fullStars
              ? 'text-yellow-400 fill-current'
              : i === fullStars && hasHalfStar
              ? 'text-yellow-400 fill-current opacity-50'
              : 'text-gray-300'
          }`}
        />
      );
    }
    return stars;
  };

  return (
    <div className="space-y-6">
      {/* Rating Card */}
      <div className="bg-white rounded-lg shadow-md p-6 border">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-2xl font-bold text-gray-900">Resume Analysis</h2>
          <span className="text-sm text-gray-500">File: {resumeData.filename}</span>
        </div>
        
        <div className="flex items-center space-x-4 mb-6">
          <div className="flex items-center space-x-2">
            <div className="flex">{renderStars(resumeData.resume_rating)}</div>
            <span className={`text-2xl font-bold ${getRatingColor(resumeData.resume_rating)}`}>
              {resumeData.resume_rating?.toFixed(1) || 'N/A'}/10
            </span>
          </div>
        </div>
      </div>

      {/* Personal Information */}
      <div className="bg-white rounded-lg shadow-md p-6 border">
        <div className="flex items-center mb-4">
          <User className="w-6 h-6 text-blue-600 mr-2" />
          <h3 className="text-xl font-semibold text-gray-900">Personal Information</h3>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {resumeData.name && (
            <div className="flex items-center space-x-2">
              <User className="w-4 h-4 text-gray-500" />
              <span className="font-medium">{resumeData.name}</span>
            </div>
          )}
          {resumeData.email && (
            <div className="flex items-center space-x-2">
              <Mail className="w-4 h-4 text-gray-500" />
              <span>{resumeData.email}</span>
            </div>
          )}
          {resumeData.phone && (
            <div className="flex items-center space-x-2">
              <Phone className="w-4 h-4 text-gray-500" />
              <span>{resumeData.phone}</span>
            </div>
          )}
          {resumeData.location && (
            <div className="flex items-center space-x-2">
              <MapPin className="w-4 h-4 text-gray-500" />
              <span>{resumeData.location}</span>
            </div>
          )}
          {resumeData.linkedin && (
            <div className="flex items-center space-x-2">
              <Linkedin className="w-4 h-4 text-blue-600" />
              <a href={resumeData.linkedin} className="text-blue-600 hover:underline" target="_blank" rel="noopener noreferrer">
                LinkedIn Profile
              </a>
            </div>
          )}
          {resumeData.github && (
            <div className="flex items-center space-x-2">
              <Github className="w-4 h-4 text-gray-800" />
              <a href={resumeData.github} className="text-blue-600 hover:underline" target="_blank" rel="noopener noreferrer">
                GitHub Profile
              </a>
            </div>
          )}
          {resumeData.website && (
            <div className="flex items-center space-x-2">
              <Globe className="w-4 h-4 text-gray-500" />
              <a href={resumeData.website} className="text-blue-600 hover:underline" target="_blank" rel="noopener noreferrer">
                Website
              </a>
            </div>
          )}
        </div>

        {resumeData.summary && (
          <div className="mt-4 p-4 bg-gray-50 rounded-lg">
            <h4 className="font-medium text-gray-900 mb-2">Professional Summary</h4>
            <p className="text-gray-700">{resumeData.summary}</p>
          </div>
        )}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Skills */}
        <div className="bg-white rounded-lg shadow-md p-6 border">
          <h3 className="text-xl font-semibold text-gray-900 mb-4">Skills</h3>
          
          {resumeData.core_skills.length > 0 && (
            <div className="mb-4">
              <h4 className="font-medium text-gray-700 mb-2">Technical Skills</h4>
              <div className="flex flex-wrap gap-2">
                {resumeData.core_skills.map((skill, index) => (
                  <span
                    key={index}
                    className="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm font-medium"
                  >
                    {skill}
                  </span>
                ))}
              </div>
            </div>
          )}

          {resumeData.soft_skills.length > 0 && (
            <div className="mb-4">
              <h4 className="font-medium text-gray-700 mb-2">Soft Skills</h4>
              <div className="flex flex-wrap gap-2">
                {resumeData.soft_skills.map((skill, index) => (
                  <span
                    key={index}
                    className="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm font-medium"
                  >
                    {skill}
                  </span>
                ))}
              </div>
            </div>
          )}

          {resumeData.languages.length > 0 && (
            <div>
              <h4 className="font-medium text-gray-700 mb-2">Languages</h4>
              <div className="flex flex-wrap gap-2">
                {resumeData.languages.map((language, index) => (
                  <span
                    key={index}
                    className="px-3 py-1 bg-purple-100 text-purple-800 rounded-full text-sm font-medium"
                  >
                    {language}
                  </span>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* Work Experience */}
        <div className="bg-white rounded-lg shadow-md p-6 border">
          <h3 className="text-xl font-semibold text-gray-900 mb-4">Work Experience</h3>
          
          {resumeData.work_experience.length > 0 ? (
            <div className="space-y-4">
              {resumeData.work_experience.map((job, index) => (
                <div key={index} className="border-l-4 border-blue-500 pl-4">
                  <h4 className="font-medium text-gray-900">{job.title}</h4>
                  {job.description && (
                    <p className="text-sm text-gray-600 mt-1">{job.description}</p>
                  )}
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No work experience found</p>
          )}
        </div>
      </div>

      {/* Education & Projects */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Education */}
        <div className="bg-white rounded-lg shadow-md p-6 border">
          <h3 className="text-xl font-semibold text-gray-900 mb-4">Education</h3>
          
          {resumeData.education.length > 0 ? (
            <div className="space-y-3">
              {resumeData.education.map((edu, index) => (
                <div key={index}>
                  <h4 className="font-medium text-gray-900">{edu.degree}</h4>
                  {edu.institution && (
                    <p className="text-sm text-gray-600">{edu.institution}</p>
                  )}
                  {edu.year && (
                    <p className="text-sm text-gray-500">{edu.year}</p>
                  )}
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No education information found</p>
          )}
        </div>

        {/* Projects */}
        <div className="bg-white rounded-lg shadow-md p-6 border">
          <h3 className="text-xl font-semibold text-gray-900 mb-4">Projects</h3>
          
          {resumeData.projects.length > 0 ? (
            <div className="space-y-3">
              {resumeData.projects.map((project, index) => (
                <div key={index}>
                  <h4 className="font-medium text-gray-900">{project.name}</h4>
                  {project.description && (
                    <p className="text-sm text-gray-600">{project.description}</p>
                  )}
                  {project.technologies && (
                    <p className="text-sm text-gray-500">{project.technologies}</p>
                  )}
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No projects found</p>
          )}
        </div>
      </div>

      {/* AI Suggestions */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Improvement Areas */}
        <div className="bg-white rounded-lg shadow-md p-6 border">
          <div className="flex items-center mb-4">
            <Target className="w-6 h-6 text-orange-600 mr-2" />
            <h3 className="text-xl font-semibold text-gray-900">Areas for Improvement</h3>
          </div>
          
          <div className="prose prose-sm max-w-none">
            <p className="text-gray-700 leading-relaxed">
              {resumeData.improvement_areas || 'No specific improvement areas identified.'}
            </p>
          </div>
        </div>

        {/* Upskill Suggestions */}
        <div className="bg-white rounded-lg shadow-md p-6 border">
          <div className="flex items-center mb-4">
            <TrendingUp className="w-6 h-6 text-green-600 mr-2" />
            <h3 className="text-xl font-semibold text-gray-900">Upskill Suggestions</h3>
          </div>
          
          <div className="prose prose-sm max-w-none">
            <p className="text-gray-700 leading-relaxed">
              {resumeData.upskill_suggestions || 'Continue learning relevant technologies in your field.'}
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};