from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('visitor', 'Visitor'),
        ('startup', 'Startup'),
        ('investor', 'Investor'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='visitor')
    payment_status = models.BooleanField(default=False)
    subscription_expiry = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.email} - {self.role}"
    
    def is_paid_user(self):
        if self.role == 'visitor':
            return False
        if self.payment_status and self.subscription_expiry:
            from django.utils import timezone
            return timezone.now() < self.subscription_expiry
        return False
