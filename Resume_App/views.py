from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ResumeUploadForm
from .models import Resume
from .utils import analyze_resume
import json


def upload_resume(request):
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            resume_instance = Resume(resume_file=request.FILES['resume_file'])
            resume_instance.save()

            analysis = analyze_resume(resume_instance.resume_file.path)
            resume_instance.analysis_result = json.dumps(analysis)
            resume_instance.save()

            messages.success(request, f'Resume analyzed! ATS Score: {analysis["ats_score"]}/100')
            return redirect('list_resumes')
    else:
        form = ResumeUploadForm()
    return render(request, 'resume_app/upload.html', {'form': form})


def list_resumes(request):
    resumes = Resume.objects.all().order_by('-uploaded_at')
    return render(request, 'resume_app/list.html', {'resumes': resumes})