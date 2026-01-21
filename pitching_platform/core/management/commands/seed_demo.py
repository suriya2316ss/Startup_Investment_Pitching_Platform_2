from django.core.management.base import BaseCommand
from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp
from django.contrib.auth import get_user_model
from startups.models import Startup, IdeaPost
from investors.models import Investor


class Command(BaseCommand):
    help = "Seed demo data: social apps, users, profiles, ideas."

    def handle(self, *args, **options):
        User = get_user_model()

        # Ensure default site exists
        site, _ = Site.objects.get_or_create(id=1, defaults={"domain": "localhost", "name": "Localhost"})

        # Create dummy SocialApp entries so templates do not error
        social_providers = [
            ("google", "Google"),
            ("facebook", "Facebook"),
            ("linkedin_oauth2", "LinkedIn"),
            ("instagram", "Instagram"),
        ]
        for provider, name in social_providers:
            app, created = SocialApp.objects.get_or_create(
                provider=provider,
                name=name,
                defaults={
                    "client_id": f"{provider}-demo-id",
                    "secret": f"{provider}-demo-secret",
                    "key": "",
                },
            )
            if created:
                app.sites.add(site)
                self.stdout.write(self.style.SUCCESS(f"Created SocialApp for {provider}"))
            elif site not in app.sites.all():
                app.sites.add(site)
                self.stdout.write(self.style.SUCCESS(f"Linked SocialApp {provider} to default site"))

        # Create demo users
        startup_user, _ = User.objects.get_or_create(
            email="startup@example.com",
            defaults={"username": "startup_demo", "role": "startup"},
        )
        startup_user.set_password("demo1234")
        startup_user.payment_status = True
        startup_user.save()

        investor_user, _ = User.objects.get_or_create(
            email="investor@example.com",
            defaults={"username": "investor_demo", "role": "investor"},
        )
        investor_user.set_password("demo1234")
        investor_user.payment_status = True
        investor_user.save()

        # Create profiles
        startup_profile, _ = Startup.objects.get_or_create(
            user=startup_user,
            defaults={
                "company_name": "Demo Startup",
                "description": "We are building an AI-powered marketplace.",
                "contact_email": "founder@demostartup.com",
                "mobile": "+1-555-0100",
                "linkedin_id": "https://www.linkedin.com/in/demostartup",
                "github": "https://github.com/demostartup",
            },
        )

        investor_profile, _ = Investor.objects.get_or_create(
            user=investor_user,
            defaults={
                "name": "Demo Investor",
                "company_name": "Demo Capital",
                "description": "Early stage investor focusing on SaaS and AI.",
                "contact_email": "investor@democapital.com",
                "mobile": "+1-555-0200",
                "linkedin_id": "https://www.linkedin.com/in/demoinvestor",
                "github": "https://github.com/demoinvestor",
                "investment_focus": "SaaS, AI, Marketplaces",
            },
        )

        # Create idea posts
        IdeaPost.objects.get_or_create(
            startup=startup_profile,
            title="AI-Powered Startup Matching",
            defaults={
                "description": "Platform that matches startups with investors using AI-driven profiles.",
                "industry": "saas",
                "funding_needed": 250000,
                "contact_details": "Email us to discuss details.",
            },
        )

        IdeaPost.objects.get_or_create(
            startup=startup_profile,
            title="Marketplace Analytics",
            defaults={
                "description": "Analytics suite for two-sided marketplaces with cohort tracking.",
                "industry": "tech",
                "funding_needed": 150000,
                "contact_details": "Contact founder@demostartup.com",
            },
        )

        self.stdout.write(self.style.SUCCESS("Demo data seeded successfully."))



