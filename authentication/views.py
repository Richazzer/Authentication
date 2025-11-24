from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods

def home(request):
    if request.user.is_authenticated:
        return render(request, 'home.html', {'user': request.user})
    return render(request, 'home.html')

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

@require_http_methods(["GET"])
def google_login(request):
    try:
        from allauth.socialaccount.models import SocialApp
        app = SocialApp.objects.get(provider='google')
        return redirect(f'/accounts/google/login/')
    except:
        return redirect('account_login')

@require_http_methods(["GET"])
def microsoft_login(request):
    try:
        from allauth.socialaccount.models import SocialApp
        app = SocialApp.objects.get(provider='microsoft')
        return redirect(f'/accounts/microsoft/login/')
    except:
        return redirect('account_login')

@require_http_methods(["GET"])
def apple_login(request):
    try:
        from allauth.socialaccount.models import SocialApp
        app = SocialApp.objects.get(provider='apple')
        return redirect(f'/accounts/apple/login/')
    except:
        return redirect('account_login')