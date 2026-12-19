from django.db import models
from django.contrib.auth.models import User
from django.db import models
from django.db import models
from django.contrib.auth.models import User
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name="profile")
    phone = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    report_type = models.CharField(max_length=100, null=True, blank=True)
    gender = models.CharField(max_length=10, choices=[("Male", "Male"), ("Female", "Female"), ("Other", "Other")], null=True, blank=True)
    dob = models.DateField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.user.username
from django.contrib.auth.models import User
from django.db import models

class Report(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_image = models.ImageField(upload_to='uploads/', null = "False")
    predicted_disease = models.CharField(max_length=100, default =0.0)
    confidence = models.FloatField(default=0.0)
    features = models.JSONField(default=dict, blank=True, null=True)  # Add this!
    created_at = models.DateTimeField(auto_now_add=True)
    prediction = models.CharField(max_length=100,)
    def __str__(self):
        return f"{self.user.username} - {self.predicted_disease} - {self.created_at}"

