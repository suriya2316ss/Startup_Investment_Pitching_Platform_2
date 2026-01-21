from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('subscription/', views.subscription, name='subscription'),
    path('success/', views.payment_success, name='success'),
    path('cancel/', views.payment_cancel, name='cancel'),
    path('deals/', views.deal_list, name='deal_list'),
    path('deals/create/', views.create_deal, name='create_deal'),
]

