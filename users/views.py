from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import UserProfile, EmailVerification
from .utils import send_otp_email

@login_required
def profile(request):
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    return render(request, 'users/profile.html', {'profile': profile})

@login_required
def edit_profile(request):
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        profile.phone_number = request.POST.get('phone_number', profile.phone_number)
        profile.bio = request.POST.get('bio', profile.bio)
        profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('users:profile')
    
    return render(request, 'users/edit_profile.html', {'profile': profile})

@require_http_methods(["GET", "POST"])
def send_verification_email(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        user = request.user if request.user.is_authenticated else None
        
        if not user:
            messages.error(request, 'You must be logged in.')
            return redirect('account_login')
        
        # Create or update verification record
        verification, created = EmailVerification.objects.get_or_create(user=user)
        verification.email = email
        verification.attempts = 0
        otp = verification.generate_otp()
        
        try:
            send_otp_email(email, otp, user.username)
            messages.success(request, 'OTP sent to your email!')
            return redirect('users:verify_email')
        except Exception as e:
            messages.error(request, f'Failed to send email: {str(e)}')
            return redirect('users:send_verification_email')
    
    return render(request, 'users/send_verification_email.html')

@require_http_methods(["GET", "POST"])
def verify_email(request):
    if not request.user.is_authenticated:
        messages.error(request, 'You must be logged in.')
        return redirect('account_login')
    
    try:
        verification = request.user.email_verification
    except EmailVerification.DoesNotExist:
        messages.error(request, 'No verification request found. Please request a new OTP.')
        return redirect('users:send_verification_email')
    
    if request.method == 'POST':
        otp = request.POST.get('otp', '').strip()
        
        if verification.is_otp_expired():
            messages.error(request, 'OTP has expired. Please request a new one.')
            verification.delete()
            return redirect('users:send_verification_email')
        
        if verification.attempts >= 5:
            messages.error(request, 'Too many failed attempts. Please request a new OTP.')
            verification.delete()
            return redirect('users:send_verification_email')
        
        if otp == verification.otp:
            # Email verified
            verification.is_verified = True
            verification.save()
            
            # Update profile
            profile = request.user.profile
            profile.email_verified = True
            profile.save()
            
            # Update user email
            request.user.email = verification.email
            request.user.save()
            
            messages.success(request, 'Email verified successfully!')
            return redirect('users:profile')
        else:
            verification.attempts += 1
            verification.save()
            remaining = 5 - verification.attempts
            messages.error(request, f'Invalid OTP. {remaining} attempts remaining.')
    
    return render(request, 'users/verify_email.html', {'email': verification.email})
