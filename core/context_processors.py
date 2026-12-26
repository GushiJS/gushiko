"""
Context processors globales para plantillas de Gushi-Ko.
"""

from datetime import datetime
from django.conf import settings
from .utils import WHATSAPP_MESSAGES, build_whatsapp_url


def site_settings(request):
    """Expone configuración de contacto, WhatsApp y rutas globales en todas las plantillas."""
    service_urls = {
        key.replace('-', '_'): build_whatsapp_url(msg)
        for key, msg in WHATSAPP_MESSAGES.items()
    }
    return {
        'WHATSAPP_NUMBER': getattr(settings, 'WHATSAPP_NUMBER', '56972446332'),
        'WHATSAPP_DISPLAY': '+56 9 7244 6332',
        'CONTACT_EMAIL': 'gushikosolutions@gmail.com',
        'INSTAGRAM_URL': 'https://www.instagram.com/gushi_ko.cl/',
        'WHATSAPP_GENERAL_URL': service_urls['general'],
        'WHATSAPP_URLS': service_urls,
        'SITE_URL': getattr(settings, 'SITE_URL', 'https://www.gushi-ko.cl'),
        'CURRENT_YEAR': datetime.now().year,
    }
