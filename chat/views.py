from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import ChatSession, Message
import json

@login_required
def chat_home(request):
    """Main chat interface"""
    # Get or create a chat session
    session_id = request.GET.get('session')
    
    if session_id:
        session = get_object_or_404(ChatSession, id=session_id, user=request.user)
    else:
        # Create a new session
        session = ChatSession.objects.create(user=request.user)
        return redirect(f'/chat/?session={session.id}')
    
    # Get all sessions for sidebar
    sessions = ChatSession.objects.filter(user=request.user)
    
    # Get messages for current session
    messages = session.messages.all()
    
    context = {
        'current_session': session,
        'sessions': sessions,
        'messages': messages,
    }
    
    return render(request, 'chat/chat.html', context)

@login_required
@require_http_methods(["POST"])
def send_message(request):
    """Handle sending a message and getting AI response"""
    try:
        data = json.loads(request.body)
        session_id = data.get('session_id')
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return JsonResponse({'error': 'Message cannot be empty'}, status=400)
        
        session = get_object_or_404(ChatSession, id=session_id, user=request.user)
        
        # Save user message
        user_msg = Message.objects.create(
            session=session,
            content=user_message,
            is_from_user=True
        )
        
        # Update session title with first message
        if session.messages.count() == 1:
            session.title = user_message[:50]
            session.save()
        
        # Generate AI response (mock for now - you can integrate real AI later)
        ai_response = generate_ai_response(user_message)
        
        # Save AI response
        ai_msg = Message.objects.create(
            session=session,
            content=ai_response,
            is_from_user=False
        )
        
        return JsonResponse({
            'success': True,
            'user_message': {
                'id': user_msg.id,
                'content': user_msg.content,
                'created_at': user_msg.created_at.isoformat()
            },
            'ai_message': {
                'id': ai_msg.id,
                'content': ai_msg.content,
                'created_at': ai_msg.created_at.isoformat()
            }
        })
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@login_required
@require_http_methods(["POST"])
def new_chat(request):
    """Create a new chat session"""
    session = ChatSession.objects.create(user=request.user)
    return JsonResponse({
        'success': True,
        'session_id': session.id,
        'redirect_url': f'/chat/?session={session.id}'
    })

@login_required
@require_http_methods(["POST"])
def delete_session(request, session_id):
    """Delete a chat session"""
    session = get_object_or_404(ChatSession, id=session_id, user=request.user)
    session.delete()
    return JsonResponse({'success': True})

def generate_ai_response(user_message):
    """
    Generate AI response - This is a mock implementation.
    You can integrate with OpenAI, Anthropic, or other AI APIs later.
    """
    responses = {
        'hello': 'Hello! How can I assist you today?',
        'hi': 'Hi there! What can I help you with?',
        'how are you': 'I\'m doing great, thank you for asking! How can I help you today?',
        'what is your name': 'I\'m Superauth AI, your intelligent assistant. How can I help you?',
        'help': 'I\'m here to help! You can ask me anything, and I\'ll do my best to assist you.',
    }
    
    # Check for keyword matches
    message_lower = user_message.lower()
    for key, response in responses.items():
        if key in message_lower:
            return response
    
    # Default response
    return f"Thanks for your message: '{user_message}'. I'm a demonstration AI assistant. In a production environment, this would be connected to a real AI service like OpenAI's GPT or Google's Gemini."
