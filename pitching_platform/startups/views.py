from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Startup, IdeaPost
from investors.models import Investor


@login_required
def dashboard(request):
    """Startup dashboard"""
    if request.user.role != 'startup':
        messages.error(request, 'Access denied. Startup portal only.')
        return redirect('core:home')
    
    try:
        startup = request.user.startup_profile
    except Startup.DoesNotExist:
        return redirect('startups:create_profile')
    
    ideas = IdeaPost.objects.filter(startup=startup)
    
    context = {
        'startup': startup,
        'ideas': ideas,
    }
    return render(request, 'startups/dashboard.html', context)


@login_required
def create_profile(request):
    """Create startup profile"""
    if request.user.role != 'startup':
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    if request.method == 'POST':
        company_name = request.POST.get('company_name')
        description = request.POST.get('description')
        contact_email = request.POST.get('contact_email')
        mobile = request.POST.get('mobile', '')
        linkedin_id = request.POST.get('linkedin_id', '')
        github = request.POST.get('github', '')
        
        startup, created = Startup.objects.get_or_create(
            user=request.user,
            defaults={
                'company_name': company_name,
                'description': description,
                'contact_email': contact_email,
                'mobile': mobile if mobile else None,
                'linkedin_id': linkedin_id if linkedin_id else None,
                'github': github if github else None,
            }
        )
        
        if not created:
            startup.company_name = company_name
            startup.description = description
            startup.contact_email = contact_email
            startup.mobile = mobile if mobile else None
            startup.linkedin_id = linkedin_id if linkedin_id else None
            startup.github = github if github else None
            startup.save()
        
        messages.success(request, 'Profile created successfully!')
        return redirect('startups:dashboard')
    
    return render(request, 'startups/create_profile.html')


@login_required
def post_idea(request):
    """Post a new idea"""
    if request.user.role != 'startup':
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    try:
        startup = request.user.startup_profile
    except Startup.DoesNotExist:
        messages.error(request, 'Please create your profile first.')
        return redirect('startups:create_profile')
    
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        industry = request.POST.get('industry')
        funding_needed = request.POST.get('funding_needed')
        contact_details = request.POST.get('contact_details', '')
        
        IdeaPost.objects.create(
            startup=startup,
            title=title,
            description=description,
            industry=industry,
            funding_needed=funding_needed,
            contact_details=contact_details,
        )
        
        messages.success(request, 'Idea posted successfully!')
        return redirect('startups:dashboard')
    
    return render(request, 'startups/post_idea.html')


@login_required
def view_investors(request):
    """View all investors"""
    if request.user.role != 'startup':
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    investors = Investor.objects.all()
    search_query = request.GET.get('search', '')
    
    if search_query:
        investors = investors.filter(
            Q(name__icontains=search_query) |
            Q(company_name__icontains=search_query) |
            Q(investment_focus__icontains=search_query)
        )
    
    context = {
        'investors': investors,
        'search_query': search_query,
    }
    return render(request, 'startups/investor_list.html', context)


@login_required
def investor_detail(request, investor_id):
    """View investor details"""
    if request.user.role != 'startup':
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    investor = get_object_or_404(Investor, id=investor_id)
    
    context = {
        'investor': investor,
    }
    return render(request, 'startups/investor_detail.html', context)
