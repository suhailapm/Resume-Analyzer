from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from Admin_App.forms import FacultyForm
from Admin_App.models import Resume_Suggestion
from Resume_App.forms import ResumeUploadForm
from Resume_App.models import Resume
from django.db.models import Avg



def dashboard(request):
    resumes = Resume.objects.all()
    total = Resume.objects.count()

    return render(request, "admin_panel/dashboard.html", {"resumes": resumes, "total": total})
def faculty_view(request,pk):
    resume = Resume.objects.get(pk=pk)
    total = Resume.objects.count()
    if request.method == "POST":
        form = FacultyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("admin_dashboard")
    else:
        form = FacultyForm()
    return render(request, "admin_panel/admin_approve.html", {"resume": resume, "form": form,"total": total})
def resume_view(request,pk):
    resume = Resume.objects.get(pk=pk)
    resume_suggest=Resume_Suggestion.objects.get(pk=pk)
    total = Resume.objects.count()
    return render(request, "admin_panel/resume_list.html", {"resume": resume, "total": total, "resume_suggest": resume_suggest})