from rest_framework import serializers
from .models import Resume
import PyPDF2
import re
from datetime import datetime


def extract_text(file):
    if file.name.endswith('.pdf'):
        with open(file.path, 'rb') as f:
            pdf = PyPDF2.PdfReader(f)
            return ' '.join([page.extract_text() for page in pdf.pages])
    return ""


def simple_parse(text):
    text_lower = text.lower()

    # Skills for ATS
    skills = ['python', 'django', 'react', 'java', 'javascript', 'c++', 'sql',
              'git', 'docker', 'aws', 'teaching', 'ms office', 'leadership']
    found_skills = [s.capitalize() for s in skills if re.search(r'\b' + re.escape(s) + r'\b', text_lower)]

    # Experience dates (professional experience only)
    exp_patterns = [
        r'(\d{4})\s*[-–]\s*(\d{4}|present)',
        r'(\d{4})\s*to\s*(\d{4}|present)',
        r'(\w{3}\s+\d{4})\s*[-–]\s*(\w{3}\s+\d{4}|present)'
    ]

    all_dates = []
    for pattern in exp_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            try:
                start = int(match[0])
                end = datetime.now().year if 'present' in match[1].lower() else int(match[1])
                all_dates.append((start, end))
            except:
                continue

    # Calculate career gaps (only between professional experience)
    gaps = []
    total_experience_years = 0

    if len(all_dates) > 1:
        all_dates.sort()
        for i in range(1, len(all_dates)):
            start_prev, end_prev = all_dates[i - 1]
            start_next, end_next = all_dates[i]

            gap_years = start_next - end_prev
            total_experience_years += (end_prev - start_prev)

            if gap_years > 1:  # 1+ year gap
                gaps.append({
                    'gap_years': gap_years,
                    'period': f"{end_prev}-{start_next}",
                    'months': gap_years * 12
                })

    # ATS Score calculation (0-100)
    ats_score = 0

    # Skills (30 points)
    ats_score += min(len(found_skills) * 3, 30)

    # Experience (30 points)
    total_career_years = datetime.now().year - min([d[0] for d in all_dates]) if all_dates else 0
    exp_score = min((total_experience_years / max(total_career_years, 1)) * 30, 30)
    ats_score += exp_score

    # No major gaps (20 points)
    gap_penalty = len(gaps) * 5
    ats_score += max(20 - gap_penalty, 0)

    # Keywords & formatting (20 points base)
    ats_score += 20

    return {
        'skills': found_skills[:10],

        'recommendations': [
            f'ATS Score: {ats_score:.0f}/100',
            f'Experience: {total_experience_years:.1f} years',
            *(['Fix {gap["months"]}m gap ({gap["period"]})' for gap in gaps[:2]] if gaps else [' No career gaps!']),
            'Recommented Courses: Django/React/SQL for Kerala IT jobs' if len(found_skills) < 5 else 'Strong skills!'
        ]
    }


class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ['id', 'file', 'extracted_data', 'uploaded_at']

    def create(self, validated_data):
        resume = Resume.objects.create(file=validated_data['file'])
        text = extract_text(resume.file)
        resume.extracted_data = simple_parse(text)
        resume.save()
        return resume