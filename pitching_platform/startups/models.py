from django.db import models
from accounts.models import User


class Startup(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='startup_profile')
    company_name = models.CharField(max_length=200)
    description = models.TextField()
    contact_email = models.EmailField()
    mobile = models.CharField(max_length=20, blank=True, null=True)
    linkedin_id = models.URLField(blank=True, null=True)
    github = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.company_name


class IdeaPost(models.Model):
    INDUSTRY_CHOICES = [
        ('tech', 'Technology'),
        ('healthcare', 'Healthcare'),
        ('finance', 'Finance'),
        ('education', 'Education'),
        ('ecommerce', 'E-commerce'),
        ('saas', 'SaaS'),
        ('other', 'Other'),
    ]
    
    startup = models.ForeignKey(Startup, on_delete=models.CASCADE, related_name='ideas')
    title = models.CharField(max_length=200)
    description = models.TextField()
    industry = models.CharField(max_length=50, choices=INDUSTRY_CHOICES)
    funding_needed = models.DecimalField(max_digits=12, decimal_places=2)
    contact_details = models.TextField(help_text="Additional contact information")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.startup.company_name}"
