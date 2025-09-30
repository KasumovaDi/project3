from django.contrib import admin
from .models import Project1, Category

class Project1Admin(admin.ModelAdmin):
    list_display = ('title', 'description', 'category')
    list_filter = ('category',)
admin.site.register(Project1, Project1Admin)
admin.site.register(Category)