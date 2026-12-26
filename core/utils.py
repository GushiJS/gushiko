"""
Utilidades compartidas de Gushi-Ko, incluyendo generación segura de enlaces de WhatsApp.
"""

from urllib.parse import quote
from django.conf import settings

WHATSAPP_MESSAGES = {
    'general': 'Hola, quiero conocer los servicios de Gushi-Ko y conversar sobre un proyecto',
    'desarrollo-web': (
        'Hola, estoy interesado/a en contratar el servicio de desarrollo web de Gushi-Ko. '
        'Me gustaría recibir información y una cotización'
    ),
    'sistemas-a-medida': (
        'Hola, necesito desarrollar un sistema a medida para mi negocio. '
        'Quisiera conversar sobre los requisitos y recibir una cotización'
    ),
    'mantencion-web': 'Hola, necesito información sobre los planes de mantenimiento web de Gushi-Ko',
    'redes-sociales': 'Hola, estoy interesado/a en contratar el servicio de gestión de redes sociales de Gushi-Ko',
}


def build_whatsapp_url(message: str) -> str:
    """Construye una URL oficial de WhatsApp con el mensaje codificado de forma segura."""
    number = getattr(settings, 'WHATSAPP_NUMBER', '56972446332')
    encoded_message = quote(message.strip(), safe='')
    return f'https://wa.me/{number}?text={encoded_message}'


def get_service_whatsapp_url(slug: str) -> str:
    """Devuelve la URL de WhatsApp contextualizada para un servicio o consulta general."""
    message = WHATSAPP_MESSAGES.get(slug, WHATSAPP_MESSAGES['general'])
    return build_whatsapp_url(message)
