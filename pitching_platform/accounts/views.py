from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.urls import reverse
from .models import User
from startups.models import Startup
from investors.models import Investor


@login_required
def profile(request):
    """User profile page"""
    user = request.user
    
    # Get profile based on role
    startup_profile = None
    investor_profile = None
    
    if user.role == 'startup':
        try:
            startup_profile = user.startup_profile
        except Startup.DoesNotExist:
            pass
    elif user.role == 'investor':
        try:
            investor_profile = user.investor_profile
        except Investor.DoesNotExist:
            pass
    
    context = {
        'startup_profile': startup_profile,
        'investor_profile': investor_profile,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def select_role(request):
    """Select role after social login"""
    # If user already has a role and is paid, redirect to dashboard
    if request.user.role != 'visitor' and request.user.is_paid_user():
        if request.user.role == 'startup':
            return redirect('startups:dashboard')
        elif request.user.role == 'investor':
            return redirect('investors:dashboard')
    
    if request.method == 'POST':
        role = request.POST.get('role')
        if role in ['startup', 'investor', 'visitor']:
            user = request.user
            user.role = role
            user.save()
            
            if role == 'startup':
                # Check if payment is required
                if not user.is_paid_user():
                    return redirect('payments:subscription')
                return redirect('startups:dashboard')
            elif role == 'investor':
                # Check if payment is required
                if not user.is_paid_user():
                    return redirect('payments:subscription')
                return redirect('investors:dashboard')
            else:
                return redirect('core:home')
    
    return render(request, 'accounts/select_role.html')
