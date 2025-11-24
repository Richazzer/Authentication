from django.contrib import admin
from .models import UserProfile, EmailVerification

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number', 'email_verified', 'created_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(EmailVerification)
class EmailVerificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'email', 'is_verified', 'attempts', 'created_at')
    search_fields = ('user__username', 'email')
    readonly_fields = ('created_at', 'otp')
