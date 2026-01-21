# Startup Investment Pitching Platform

A Django-based platform that bridges the gap between startups and investors, allowing startups to post their ideas and investors to discover and contact them.

## Features

- **Three User Roles:**
  - **Visitors**: View basic information (names only)
  - **Startups**: Post ideas, view investors, contact investors (paid portal)
  - **Investors**: Browse startups, view idea details, contact startups (paid portal)

- **Social Authentication**: Login with Google, Facebook, Instagram, and LinkedIn
- **Payment Integration**: Stripe integration for subscription payments
- **Commission System**: 5% commission tracking on successful investments
- **Modern UI**: Responsive design with custom CSS

## Tech Stack

- **Backend**: Django 4.2
- **Database**: MySQL
- **Frontend**: HTML, CSS, JavaScript
- **Authentication**: django-allauth
- **Payments**: Stripe

## Setup Instructions

### 1. Prerequisites

- Python 3.8+
- MySQL Server
- pip

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Database Setup

1. Create a MySQL database:
```sql
CREATE DATABASE pitching_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Update database settings in `pitching_platform/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'pitching_platform',
        'USER': 'your_mysql_user',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Configure Social Authentication

1. Go to Django admin panel
2. Add social applications for:
   - Google OAuth2
   - Facebook
   - LinkedIn OAuth2
   - Instagram

3. Update `pitching_platform/settings.py` with your OAuth credentials

### 7. Configure Stripe (Optional for Testing)

Update `pitching_platform/settings.py`:
```python
STRIPE_PUBLIC_KEY = 'your_stripe_public_key'
STRIPE_SECRET_KEY = 'your_stripe_secret_key'
```

### 8. Run the Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to access the platform.

## Project Structure

```
pitching_platform/
├── accounts/          # User authentication and profiles
├── startups/          # Startup portal functionality
├── investors/         # Investor portal functionality
├── payments/          # Payment and commission tracking
├── core/              # Core views and utilities
├── templates/         # HTML templates
├── static/            # CSS, JS, images
└── pitching_platform/ # Project settings
```

## Usage

1. **For Startups:**
   - Sign up/Login
   - Select "Startup" role
   - Pay subscription fee
   - Create profile
   - Post ideas
   - Browse and contact investors

2. **For Investors:**
   - Sign up/Login
   - Select "Investor" role
   - Pay subscription fee
   - Create profile
   - Browse startup ideas
   - Contact startups

3. **For Visitors:**
   - Browse basic information (names only)
   - Register to access full features

## Commission System

When a startup receives investment:
- 5% commission is calculated
- Split: 3% to platform, 2% to investor (configurable)
- Tracked in InvestmentDeal model

## Notes

- Ensure MySQL server is running before starting the Django server
- Configure OAuth credentials for social login to work
- Stripe keys are required for payment processing
- Subscription is valid for 1 year from payment date

## License

This project is for educational/demonstration purposes.



