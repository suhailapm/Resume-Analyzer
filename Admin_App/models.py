from django.db import models

from Resume_App.models import Resume


# Create your models here.

class Resume_Suggestion(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    STATUS_CHOICES = [
        ('pending', 'pending'),
        ('accepted', 'accepted'),
        ('rejected', 'rejected'),
    ]
    status= models.CharField(choices=STATUS_CHOICES, max_length=20,default='pending')
    suggested_path=models.TextField()

    def __str__(self):
        return '{}'.format(self.resume)