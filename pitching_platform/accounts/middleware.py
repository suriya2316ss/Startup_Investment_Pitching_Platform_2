from django.shortcuts import redirect
from django.urls import reverse
from django.conf import settings


class PaymentRequiredMiddleware:
    """
    Middleware to check if user has paid subscription for accessing portals
    """
    def __init__(self, get_response):
        self.get_response = get_response
        self.exempt_paths = [
            '/accounts/',
            '/admin/',
            '/static/',
            '/media/',
            '/',
            '/payments/subscription/',
            '/payments/success/',
            '/payments/cancel/',
        ]
    
    def __call__(self, request):
        # Check if path requires payment
        if not any(request.path.startswith(path) for path in self.exempt_paths):
            if request.user.is_authenticated:
                if request.user.role in ['startup', 'investor']:
                    if not request.user.is_paid_user():
                        # Redirect to payment page if not paid
                        return redirect('payments:subscription')
        
        response = self.get_response(request)
        return response

