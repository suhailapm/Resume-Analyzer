from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.list_resumes, name='list_resumes'),
    path('', views.upload_resume, name='upload_resume'),
]