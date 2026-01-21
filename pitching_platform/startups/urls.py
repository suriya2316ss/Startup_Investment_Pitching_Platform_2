from django.urls import path
from . import views

app_name = 'startups'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create-profile/', views.create_profile, name='create_profile'),
    path('post-idea/', views.post_idea, name='post_idea'),
    path('investors/', views.view_investors, name='investor_list'),
    path('investors/<int:investor_id>/', views.investor_detail, name='investor_detail'),
]



