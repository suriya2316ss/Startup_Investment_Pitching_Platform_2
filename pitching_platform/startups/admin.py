from django.contrib import admin
from .models import Startup, IdeaPost


@admin.register(Startup)
class StartupAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'user', 'contact_email', 'created_at']
    list_filter = ['created_at']
    search_fields = ['company_name', 'contact_email']


@admin.register(IdeaPost)
class IdeaPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'startup', 'industry', 'funding_needed', 'created_at']
    list_filter = ['industry', 'created_at']
    search_fields = ['title', 'description']
