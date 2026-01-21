from django.contrib import admin
from .models import Investor


@admin.register(Investor)
class InvestorAdmin(admin.ModelAdmin):
    list_display = ['name', 'company_name', 'user', 'contact_email', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'company_name', 'contact_email']
