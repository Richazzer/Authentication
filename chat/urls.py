from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('', views.chat_home, name='home'),
    path('send/', views.send_message, name='send_message'),
    path('new/', views.new_chat, name='new_chat'),
    path('delete/<int:session_id>/', views.delete_session, name='delete_session'),
]
