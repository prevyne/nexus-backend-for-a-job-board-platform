from django.contrib import admin
from .models import User, Category, JobPosting, Application

admin.site.register(User)
admin.site.register(Category)
admin.site.register(JobPosting)
admin.site.register(Application)