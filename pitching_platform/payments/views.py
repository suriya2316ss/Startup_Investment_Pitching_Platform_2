import stripe
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from .models import Payment, InvestmentDeal
from accounts.models import User
from startups.models import Startup
from investors.models import Investor

# Configure Stripe (you'll need to set your keys)
if settings.STRIPE_SECRET_KEY and settings.STRIPE_SECRET_KEY != 'your_stripe_secret_key':
    stripe.api_key = settings.STRIPE_SECRET_KEY


@login_required
def subscription(request):
    """Subscription payment page"""
    if request.user.role not in ['startup', 'investor']:
        messages.error(request, 'Invalid user role.')
        return redirect('core:home')
    
    if request.user.is_paid_user():
        messages.info(request, 'You already have an active subscription.')
        return redirect('accounts:profile')
    
    # Determine subscription amount based on role
    if request.user.role == 'startup':
        amount = settings.STARTUP_SUBSCRIPTION_AMOUNT
        role_name = 'Startup'
    else:
        amount = settings.INVESTOR_SUBSCRIPTION_AMOUNT
        role_name = 'Investor'
    
    if request.method == 'POST':
        try:
            # Create Stripe payment intent
            intent = stripe.PaymentIntent.create(
                amount=int(amount),
                currency='usd',
                metadata={
                    'user_id': request.user.id,
                    'role': request.user.role,
                }
            )
            
            # Create payment record
            payment = Payment.objects.create(
                user=request.user,
                amount=amount / 100,  # Convert cents to dollars
                payment_type='subscription',
                status='pending',
                stripe_payment_intent_id=intent.id,
            )
            
            context = {
                'client_secret': intent.client_secret,
                'payment': payment,
                'amount': amount / 100,
                'role_name': role_name,
                'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
            }
            return render(request, 'payments/payment.html', context)
        
        except Exception as e:
            messages.error(request, f'Payment error: {str(e)}')
    
    context = {
        'amount': amount / 100,
        'role_name': role_name,
        'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
    }
    return render(request, 'payments/subscription.html', context)


@login_required
def payment_success(request):
    """Handle successful payment"""
    payment_intent_id = request.GET.get('payment_intent')
    
    if payment_intent_id:
        try:
            payment = Payment.objects.get(stripe_payment_intent_id=payment_intent_id)
            
            # Verify payment with Stripe
            if settings.STRIPE_SECRET_KEY and settings.STRIPE_SECRET_KEY != 'your_stripe_secret_key':
                intent = stripe.PaymentIntent.retrieve(payment_intent_id)
                
                if intent.status == 'succeeded':
                    payment.status = 'completed'
                    payment.transaction_id = payment_intent_id
                    payment.save()
                    
                    # Update user subscription
                    user = payment.user
                    user.payment_status = True
                    user.subscription_expiry = timezone.now() + timedelta(days=365)  # 1 year subscription
                    user.save()
                    
                    messages.success(request, 'Payment successful! Your subscription is now active.')
                    
                    if user.role == 'startup':
                        return redirect('startups:dashboard')
                    elif user.role == 'investor':
                        return redirect('investors:dashboard')
            else:
                # For testing without Stripe
                payment.status = 'completed'
                payment.transaction_id = payment_intent_id
                payment.save()
                
                user = payment.user
                user.payment_status = True
                user.subscription_expiry = timezone.now() + timedelta(days=365)
                user.save()
                
                messages.success(request, 'Payment successful! Your subscription is now active.')
                
                if user.role == 'startup':
                    return redirect('startups:dashboard')
                elif user.role == 'investor':
                    return redirect('investors:dashboard')
        
        except Payment.DoesNotExist:
            messages.error(request, 'Payment not found.')
        except Exception as e:
            messages.error(request, f'Error processing payment: {str(e)}')
    
    return redirect('core:home')


@login_required
def payment_cancel(request):
    """Handle cancelled payment"""
    messages.info(request, 'Payment was cancelled.')
    return redirect('payments:subscription')


@login_required
def create_deal(request):
    """Create an investment deal (for commission tracking)"""
    if request.method == 'POST':
        startup_id = request.POST.get('startup_id')
        investor_id = request.POST.get('investor_id')
        investment_amount = request.POST.get('investment_amount')
        
        try:
            startup = Startup.objects.get(id=startup_id)
            investor = Investor.objects.get(id=investor_id)
            
            deal = InvestmentDeal.objects.create(
                startup=startup,
                investor=investor,
                investment_amount=investment_amount,
                status='confirmed',
            )
            deal.calculate_commission()
            
            messages.success(request, 'Investment deal recorded successfully!')
            return redirect('payments:deal_list')
        except Exception as e:
            messages.error(request, f'Error creating deal: {str(e)}')
    
    return redirect('core:home')


@login_required
def deal_list(request):
    """List all investment deals"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    deals = InvestmentDeal.objects.all()
    context = {
        'deals': deals,
    }
    return render(request, 'payments/deal_list.html', context)
