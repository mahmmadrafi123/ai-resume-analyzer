# 🤖 AI Resume Analyzer

🚀 Live Demo:
https://ai-resume-analyzer-rafi.streamlit.app/

An AI-powered Resume Analyzer application built with Python and Streamlit.
It analyzes resumes and provides intelligent feedback regarding resume quality,
ATS compatibility, skill gaps, and interview preparation.

---

## 🚀 Features

- 📤 Resume Upload (PDF/DOCX)
- 🎯 ATS Score Generation (0-100)
- 🔍 Missing Skills Detection
- 💡 Resume Improvement Suggestions
- ❓ Interview Question Generator
- 💼 Job Description Matching
- 📊 Upload History

---

## 🛠️ Technology Stack

- **Python** - Core language
- **Streamlit** - UI Framework
- **SQLite** - Database
- **PyPDF2 / pdfplumber** - PDF Parsing
- **python-docx** - DOCX Parsing
- **Groq API  (GPT-OSS 120B)** - AI Integration

---

## 📁 Project Structure
AI_Resume_Analyzer/
├── app/
│   ├── ui/
│   ├── services/
│   ├── repositories/
│   ├── models/
│   ├── database/
│   └── utils/
├── docs/
├── tests/
├── requirements.txt
└── README.md
---

## ⚙️ Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/ai-resume-analyzer.git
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

4. Add your Groq API key in `app/services/ai_service.py`
```python
client = Groq(api_key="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")
```

5. Run the application
```bash
streamlit run main.py
```

---

## 🧪 Testing

```bash
python tests\test_resume.py
```

---

## 👨‍💻 Developer

- **Name:** SHAIK MAHAMMAD RAFI
- **Project:** AI Resume Analyzer
- **Duration:** 3-4 Weeks
