from groq import Groq
import json

# Groq API setup
client = Groq(api_key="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")

def get_response(prompt):
    """Groq API call chestundi"""
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

def analyze_ats_score(resume_text):
    prompt = f"""
    Analyze this resume and give ATS score from 0-100.
    Resume: {resume_text}
    
    Return ONLY valid JSON, no extra text:
    {{
        "total_score": 75,
        "breakdown": {{
            "contact_info": 10,
            "skills_section": 15,
            "education": 10,
            "experience": 20,
            "projects": 10,
            "certifications": 5,
            "keywords": 5
        }},
        "feedback": "Overall feedback here"
    }}
    """
    return get_response(prompt)

def detect_missing_skills(resume_text, target_role):
    prompt = f"""
    Resume: {resume_text}
    Target Role: {target_role}
    
    Return ONLY valid JSON, no extra text:
    {{
        "existing_skills": ["Python", "SQL"],
        "missing_skills": ["Docker", "AWS"],
        "recommended_skills": ["Kubernetes", "CI/CD"]
    }}
    """
    return get_response(prompt)

def generate_improvement_suggestions(resume_text):
    prompt = f"""
    Analyze this resume and give improvement suggestions:
    {resume_text}
    
    Return ONLY valid JSON, no extra text:
    {{
        "formatting_issues": [],
        "missing_sections": [],
        "weak_descriptions": [],
        "action_verb_suggestions": [],
        "keyword_suggestions": []
    }}
    """
    return get_response(prompt)

def generate_interview_questions(resume_text):
    prompt = f"""
    Based on this resume, generate interview questions:
    {resume_text}
    
    Return ONLY valid JSON, no extra text:
    {{
        "technical_questions": [],
        "hr_questions": [],
        "project_based_questions": []
    }}
    """
    return get_response(prompt)

def match_job_description(resume_text, job_description):
    prompt = f"""
    Resume: {resume_text}
    Job Description: {job_description}
    
    Return ONLY valid JSON, no extra text:
    {{
        "match_percentage": 75,
        "matching_keywords": [],
        "missing_keywords": [],
        "improvement_suggestions": []
    }}
    """
    return get_response(prompt)