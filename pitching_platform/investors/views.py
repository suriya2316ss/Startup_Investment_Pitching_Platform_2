from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Investor
from startups.models import Startup, IdeaPost


@login_required
def dashboard(request):
    """Investor dashboard"""
    if request.user.role != 'investor':
        messages.error(request, 'Access denied. Investor portal only.')
        return redirect('core:home')
    
    try:
        investor = request.user.investor_profile
    except Investor.DoesNotExist:
        return redirect('investors:create_profile')
    
    # Get recent ideas
    ideas = IdeaPost.objects.all()[:10]
    
    context = {
        'investor': investor,
        'ideas': ideas,
    }
    return render(request, 'investors/dashboard.html', context)


@login_required
def create_profile(request):
    """Create investor profile"""
    if request.user.role != 'investor':
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        company_name = request.POST.get('company_name', '')
        description = request.POST.get('description')
        contact_email = request.POST.get('contact_email')
        mobile = request.POST.get('mobile', '')
        linkedin_id = request.POST.get('linkedin_id', '')
        github = request.POST.get('github', '')
        investment_focus = request.POST.get('investment_focus', '')
        
        investor, created = Investor.objects.get_or_create(
            user=request.user,
            defaults={
                'name': name,
                'company_name': company_name if company_name else None,
                'description': description,
                'contact_email': contact_email,
                'mobile': mobile if mobile else None,
                'linkedin_id': linkedin_id if linkedin_id else None,
                'github': github if github else None,
                'investment_focus': investment_focus,
            }
        )
        
        if not created:
            investor.name = name
            investor.company_name = company_name if company_name else None
            investor.description = description
            investor.contact_email = contact_email
            investor.mobile = mobile if mobile else None
            investor.linkedin_id = linkedin_id if linkedin_id else None
            investor.github = github if github else None
            investor.investment_focus = investment_focus
            investor.save()
        
        messages.success(request, 'Profile created successfully!')
        return redirect('investors:dashboard')
    
    return render(request, 'investors/create_profile.html')


@login_required
def browse_startups(request):
    """Browse all startup ideas"""
    if request.user.role != 'investor':
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    ideas = IdeaPost.objects.all()
    search_query = request.GET.get('search', '')
    industry_filter = request.GET.get('industry', '')
    
    if search_query:
        ideas = ideas.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(startup__company_name__icontains=search_query)
        )
    
    if industry_filter:
        ideas = ideas.filter(industry=industry_filter)
    
    context = {
        'ideas': ideas,
        'search_query': search_query,
        'industry_filter': industry_filter,
        'industries': IdeaPost.INDUSTRY_CHOICES,
    }
    return render(request, 'investors/startup_list.html', context)


@login_required
def idea_detail(request, idea_id):
    """View startup idea details"""
    if request.user.role != 'investor':
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    idea = get_object_or_404(IdeaPost, id=idea_id)
    startup = idea.startup
    
    context = {
        'idea': idea,
        'startup': startup,
    }
    return render(request, 'investors/idea_detail.html', context)
