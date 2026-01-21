from django.contrib import admin
from .models import Payment, InvestmentDeal


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['user', 'amount', 'payment_type', 'status', 'transaction_id', 'created_at']
    list_filter = ['payment_type', 'status', 'created_at']
    search_fields = ['user__email', 'transaction_id']


@admin.register(InvestmentDeal)
class InvestmentDealAdmin(admin.ModelAdmin):
    list_display = ['startup', 'investor', 'investment_amount', 'commission_amount', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['startup__company_name', 'investor__name']
