from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('send-verification-email/', views.send_verification_email, name='send_verification_email'),
    path('verify-email/', views.verify_email, name='verify_email'),
]