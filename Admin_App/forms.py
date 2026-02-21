from django import forms
from .models import *

class FacultyForm(forms.ModelForm):
    class Meta:
        model = Resume_Suggestion
        fields = '__all__'