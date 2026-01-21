from django.urls import path
from . import views

app_name = 'investors'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create-profile/', views.create_profile, name='create_profile'),
    path('startups/', views.browse_startups, name='startup_list'),
    path('startups/<int:idea_id>/', views.idea_detail, name='idea_detail'),
]



