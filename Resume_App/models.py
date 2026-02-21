from django.db import models
import json

class Resume(models.Model):
    resume_file = models.FileField(upload_to='resumes/')
    analysis_result = models.TextField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def analysis_dict(self):
        return json.loads(self.analysis_result)