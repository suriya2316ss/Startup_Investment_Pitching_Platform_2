from django.db import models
from accounts.models import User


class Investor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='investor_profile')
    name = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField()
    contact_email = models.EmailField()
    mobile = models.CharField(max_length=20, blank=True, null=True)
    linkedin_id = models.URLField(blank=True, null=True)
    github = models.URLField(blank=True, null=True)
    investment_focus = models.TextField(help_text="Areas of investment interest")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
