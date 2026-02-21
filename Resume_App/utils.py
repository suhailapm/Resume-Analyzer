import re
import json
from datetime import datetime
from dateutil import parser as date_parser
from dateutil.relativedelta import relativedelta
import PyPDF2
import docx
import os


def extract_text_from_file(file_path):
    """Extract text from PDF or DOCX"""
    ext = os.path.splitext(file_path)[1].lower()

    if ext == '.pdf':
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ''
            for page in pdf_reader.pages:
                text += page.extract_text() or ''
    elif ext == '.docx':
        doc = docx.Document(file_path)
        text = '\n'.join([para.text for para in doc.paragraphs])
    else:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()

    return text.lower()


def analyze_resume(file_path):
    text = extract_text_from_file(file_path)

    # Skills (common tech skills)
    skills_keywords = [
        'python', 'django', 'react', 'javascript', 'js', 'sql', 'mysql', 'postgresql',
        'java', 'c++', 'c#', 'html', 'css', 'bootstrap', 'angular', 'node', 'aws',
        'docker', 'git', 'github', 'machine learning', 'data science', 'flask'
    ]
    found_skills = [skill for skill in skills_keywords if skill in text]

    # Education patterns
    education_keywords = ['bachelor', 'master', 'm.tech', 'b.tech', 'b.e', 'm.e', 'm.sc', 'b.sc', 'university',
                          'college']
    education = [kw for kw in education_keywords if kw in text]

    # Experience years
    exp_patterns = [
        r'(\d+(?:\.\d+)?)\s*(?:years?|yrs?|y(?:ears?)?)\s*(?:exp|experience)?',
        r'(\d+)\s*years?\s*',
        r'experience[:\s]*(\d+)'
    ]
    total_exp = 0
    for pattern in exp_patterns:
        match = re.search(pattern, text, re.I)
        if match:
            total_exp = float(match.group(1))
            break

    # Dates for career gaps
    date_patterns = r'\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4})\b'
    dates = re.findall(date_patterns, text)
    parsed_dates = []

    for date_str in dates:
        try:
            dt = date_parser.parse(date_str, fuzzy=True)
            parsed_dates.append(dt)
        except:
            continue

    parsed_dates = sorted(list(set(parsed_dates)))  # Remove duplicates

    # Calculate gaps (>6 months)
    gaps = []
    for i in range(1, len(parsed_dates)):
        if parsed_dates[i] > parsed_dates[i - 1]:
            gap_months = relativedelta(parsed_dates[i], parsed_dates[i - 1]).months + \
                         relativedelta(parsed_dates[i], parsed_dates[i - 1]).years * 12
            if gap_months > 6:
                gaps.append(
                    f"{parsed_dates[i - 1].strftime('%Y-%m')} to {parsed_dates[i].strftime('%Y-%m')} ({gap_months} months)")

    # ATS Score (keyword matching)
    job_keywords = ['python', 'django', 'react', 'javascript', 'sql', 'aws', 'git', 'docker']
    matches = sum(1 for kw in job_keywords if kw in text)
    ats_score = min(100, (matches / len(job_keywords)) * 100)

    # Course recommendations
    missing_skills = [kw for kw in job_keywords if kw not in text]
    rec_courses = {
        'python': 'Python for Everybody (Coursera)',
        'django': 'Django for Everybody (Coursera)',
        'react': 'React - The Complete Guide (Udemy)',
        'sql': 'SQL for Data Analysis (Udemy)',
        'aws': 'AWS Certified Developer (Udemy)',
        'git': 'Git & GitHub Masterclass (Udemy)'
    }
    recommendations = [rec_courses.get(skill, f'{skill.capitalize()} Fundamentals') for skill in missing_skills[:3]]

    return {
        'skills': found_skills,
        'education': education,
        'total_experience_years': round(total_exp, 1),
        'career_gaps': gaps,
        'ats_score': round(ats_score, 2),
        'recommendations': recommendations,
        'total_keywords_matched': matches
    }