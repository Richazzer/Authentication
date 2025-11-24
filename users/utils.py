from django.core.mail import send_mail
from django.conf import settings

def send_otp_email(email, otp, username):
    subject = 'Email Verification - Superauth'
    message = f"""
    Hello {username},

    Thank you for signing up with Superauth!

    Your OTP (One-Time Password) for email verification is:

    {otp}

    This OTP will expire in 10 minutes.

    If you didn't request this, please ignore this email.

    Best regards,
    Superauth Team
    """
    
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=False,
    )