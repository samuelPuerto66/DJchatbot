from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings

def index(request):
    """Página principal con instrucciones"""
    return render(request, 'chatbot/index.html', {
        'token_configured': bool(settings.TELEGRAM_TOKEN and settings.TELEGRAM_TOKEN != 'TU_TOKEN_DE_BOT_AQUI')
    })

def start_bot(request):
    """Esta vista es solo para referencia. El bot se debe iniciar desde la línea de comandos."""
    from .telegram_bot import start_bot as bot_start
    
    try:
        return HttpResponse('✅ Para iniciar el bot, ejecuta: python manage.py shell y luego import_bot()')
    except Exception as e:
        return HttpResponse(f'❌ Error: {str(e)}', status=500)
