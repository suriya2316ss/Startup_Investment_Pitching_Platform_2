# Setup Guide - Startup Investment Platform

## Quick Start

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. MySQL Database Setup

#### Create Database:
```sql
CREATE DATABASE pitching_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

#### Update settings.py:
Edit `pitching_platform/settings.py` and update the DATABASES section with your MySQL credentials:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'pitching_platform',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser
```bash
python manage.py createsuperuser
```

### 5. Configure Social Authentication

#### For Google OAuth:
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create OAuth 2.0 credentials
3. Add authorized redirect URI: `http://127.0.0.1:8000/accounts/google/login/callback/`
4. In Django admin, add Social Application:
   - Provider: Google
   - Name: Google
   - Client ID: (from Google Console)
   - Secret Key: (from Google Console)

#### For Facebook:
1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create App and get App ID and Secret
3. In Django admin, add Social Application with Facebook provider

#### For LinkedIn:
1. Go to [LinkedIn Developers](https://www.linkedin.com/developers/)
2. Create App and get Client ID and Secret
3. In Django admin, add Social Application with LinkedIn provider

#### For Instagram:
1. Go to [Facebook Developers](https://developers.facebook.com/) (Instagram uses Facebook)
2. Create App with Instagram Basic Display
3. In Django admin, add Social Application with Instagram provider

### 6. Configure Stripe (Optional for Testing)

For payment processing, update `pitching_platform/settings.py`:
```python
STRIPE_PUBLIC_KEY = 'pk_test_...'
STRIPE_SECRET_KEY = 'sk_test_...'
```

Get test keys from [Stripe Dashboard](https://dashboard.stripe.com/test/apikeys)

**Note:** For testing without Stripe, the payment flow will still work but won't process real payments.

### 7. Run Development Server
```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000`

## Testing the Platform

### As a Startup:
1. Sign up / Login (with social or email)
2. Select "Startup" role
3. Complete payment (or skip for testing)
4. Create startup profile
5. Post startup ideas
6. Browse investors
7. Contact investors

### As an Investor:
1. Sign up / Login (with social or email)
2. Select "Investor" role
3. Complete payment (or skip for testing)
4. Create investor profile
5. Browse startup ideas
6. View idea details
7. Contact startups

### As a Visitor:
1. Visit homepage
2. View basic information (names only)
3. Register to access full features

## Admin Features

Access admin at: `http://127.0.0.1:8000/admin`

- Manage users and roles
- View all payments
- Track investment deals
- Manage startups and investors
- View commission records

## Important Notes

1. **MySQL Required**: Make sure MySQL server is running before starting Django
2. **Social Login**: Configure at least one social provider for full functionality
3. **Payments**: Stripe keys needed for real payment processing
4. **Subscription**: Default subscription period is 1 year
5. **Commission**: 5% commission split (3% platform, 2% investor) - configurable in settings

## Troubleshooting

### Database Connection Error:
- Check MySQL is running
- Verify credentials in settings.py
- Ensure database exists

### Social Login Not Working:
- Verify OAuth credentials in Django admin
- Check redirect URIs match
- Ensure SITE_ID = 1 in settings.py

### Payment Issues:
- Check Stripe keys are correct
- For testing, payment will work without real Stripe keys
- Check payment status in admin panel

### Static Files Not Loading:
- Run: `python manage.py collectstatic`
- Check STATIC_URL and STATICFILES_DIRS in settings.py



