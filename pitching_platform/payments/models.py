from django.db import models
from accounts.models import User
from startups.models import Startup
from investors.models import Investor


class Payment(models.Model):
    PAYMENT_TYPE_CHOICES = [
        ('subscription', 'Subscription'),
        ('commission', 'Commission'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    transaction_id = models.CharField(max_length=200, unique=True, blank=True, null=True)
    stripe_payment_intent_id = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.payment_type} - ${self.amount}"


class InvestmentDeal(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    startup = models.ForeignKey(Startup, on_delete=models.CASCADE, related_name='deals')
    investor = models.ForeignKey(Investor, on_delete=models.CASCADE, related_name='deals')
    investment_amount = models.DecimalField(max_digits=12, decimal_places=2)
    commission_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    platform_commission = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    investor_commission = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.startup.company_name} - {self.investor.name} - ${self.investment_amount}"
    
    def calculate_commission(self):
        from django.conf import settings
        commission_percentage = settings.COMMISSION_PERCENTAGE / 100
        self.commission_amount = self.investment_amount * commission_percentage
        # Split commission: 3% platform, 2% investor (or adjust as needed)
        self.platform_commission = self.commission_amount * 0.6  # 60% of 5% = 3%
        self.investor_commission = self.commission_amount * 0.4  # 40% of 5% = 2%
        self.save()
