from django.urls import path
from core import views  # Import views from the core app

urlpatterns = [
    path('', views.home, name='home'),  # Map the home page
    path('signup/', views.sign_up, name='sign_up'),  # Map the sign up page
    path('signin/', views.sign_in, name='sign_in'),  # Map the sign in page
    path('logout/', views.log_out, name='log_out'),  # Map the logout functionality
]
