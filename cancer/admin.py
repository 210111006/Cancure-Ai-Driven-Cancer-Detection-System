from django.contrib import admin
from django.db import models  
from django.contrib.auth.models import User  

# Register your models here.
# ✅ Make sure Profile is imported
from django.contrib import admin
from .models import Profile
from .models import Report


class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'address', 'report_type', 'gender', 'dob')

admin.site.register(Profile, ProfileAdmin)


admin.site.register(Report)