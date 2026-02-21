from django.urls import path
from . import views

urlpatterns = [
    path('admin_dashboard/', views.dashboard, name='admin_dashboard'),
    path('faculty_view/<int:pk>/',views.faculty_view, name='faculty_view'),
    path('resume_view/<int:pk>/',views.resume_view, name='resume_view'),



]