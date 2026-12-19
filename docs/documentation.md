# AI Resume Analyzer - Project Documentation

## 1. Introduction
AI Resume Analyzer is an AI-powered web application built using Python and Streamlit. 
It helps job seekers analyze their resumes and get intelligent feedback to improve 
their chances of getting hired.

---

## 2. Problem Statement
Many job seekers struggle with:
- Poor resume formatting
- Missing important keywords
- Low ATS (Applicant Tracking System) scores
- Lack of guidance on skill gaps

This project solves these problems using Artificial Intelligence.

---

## 3. Objectives
- Allow users to upload PDF/DOCX resumes
- Generate ATS score between 0-100
- Detect missing skills based on target role
- Provide resume improvement suggestions
- Generate interview questions based on resume
- Match resume with job description
- Store all analysis in SQLite database

---

## 4. Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Streamlit | UI Framework |
| SQLite | Database |
| PyPDF2/pdfplumber | PDF Parsing |
| python-docx | DOCX Parsing |
| Groq API (GPT-OSS 120B) | AI Integration |
| Git/GitHub | Version Control |

---

## 5. Architecture
User Interface (Streamlit)
↓
Utils Layer
(File Parser)
↓
Service Layer
(AI Service)
↓
Repository Layer
(Database Operations)
↓
Database Layer
(SQLite)

---

## 6. Database Design

### uploads table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary Key |
| filename | TEXT | Resume filename |
| upload_time | TIMESTAMP | Upload time |
| file_type | TEXT | PDF or DOCX |

### ats_scores table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary Key |
| upload_id | INTEGER | Foreign Key |
| score | INTEGER | ATS Score |
| breakdown | TEXT | Score breakdown |

### analysis_reports table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary Key |
| upload_id | INTEGER | Foreign Key |
| report_type | TEXT | Type of report |
| content | TEXT | Report content |
| created_at | TIMESTAMP | Created time |

---

## 7. Features

### 7.1 Resume Upload
- Supports PDF and DOCX formats
- Validates file type and size
- Extracts text using pdfplumber/PyPDF2

### 7.2 ATS Score Generation
- Generates score from 0-100
- Breakdown by category
- Stores score in database

### 7.3 Missing Skills Detection
- User enters target role
- AI identifies existing skills
- Suggests missing and recommended skills

### 7.4 Resume Improvement Suggestions
- Formatting issues
- Missing sections
- Weak descriptions
- Action verb suggestions

### 7.5 Interview Question Generator
- Technical questions
- HR questions
- Project based questions

### 7.6 Job Description Matching
- Match percentage calculation
- Matching keywords
- Missing keywords
- Improvement suggestions

---

## 8. Testing

### Positive Test Cases
| Test | Input | Expected Output | Result |
|------|-------|----------------|--------|
| DB Connection | - | Connection object | ✅ Pass |
| Create Tables | - | Tables created | ✅ Pass |
| Valid PDF | PDF file | Accepted | ✅ Pass |
| Valid DOCX | DOCX file | Accepted | ✅ Pass |

### Negative Test Cases
| Test | Input | Expected Output | Result |
|------|-------|----------------|--------|
| None file | None | Error message | ✅ Pass |
| Wrong type | .txt file | Rejected | ✅ Pass |
| Empty file | Empty PDF | Rejected | ✅ Pass |

---

## 9. Installation Guide

1. Clone repository
```bash
git clone https://github.com/mahmmadrafi123/ai-resume-analyzer.git
```

2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Add Groq API key in `app/services/ai_service.py`

5. Run application
```bash
streamlit run main.py
```

---

## 10. Conclusion
AI Resume Analyzer successfully achieves all objectives. The application provides 
intelligent resume analysis using Groq AI, stores data in SQLite database, and 
offers a clean user interface built with Streamlit. All 7 test cases passed successfully.

---

## 11. Developer Information
- **Name:** SHAIK MAHAMMAD RAFI
- **Project:** AI Resume Analyzer  
- **Duration:** 3-4 Weeks
- **GitHub:** https://github.com/mahmmadrafi123/ai-resume-analyzer
