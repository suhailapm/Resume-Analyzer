from django.contrib import admin
from django.template.defaulttags import register

from .models import *
# Register your models here.
admin.site.register(Resume_Suggestion)