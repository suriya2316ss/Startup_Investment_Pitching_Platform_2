from django.shortcuts import render
from startups.models import Startup, IdeaPost
from investors.models import Investor


def home(request):
    """Home page - shows basic info for visitors"""
    startups = Startup.objects.all()[:10]
    investors = Investor.objects.all()[:10]
    
    context = {
        'startups': startups,
        'investors': investors,
    }
    return render(request, 'core/home.html', context)
