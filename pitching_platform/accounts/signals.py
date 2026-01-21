from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from allauth.account.signals import user_signed_up
from allauth.socialaccount.signals import social_account_added

User = get_user_model()


@receiver(user_signed_up)
def handle_user_signed_up(sender, request, user, **kwargs):
    """Handle user signup - redirect to role selection if role not set"""
    if not user.role or user.role == 'visitor':
        # User will be redirected to role selection page
        pass


@receiver(social_account_added)
def handle_social_account_added(sender, request, sociallogin, **kwargs):
    """Handle social account addition"""
    user = sociallogin.user
    if not user.role or user.role == 'visitor':
        # User will need to select role
        pass



