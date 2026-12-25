import logging
import time
from django.shortcuts import render
from core.utils import build_whatsapp_url
from .forms import QuoteRequestForm

logger = logging.getLogger('quotes')

RATE_LIMIT_WINDOW_SECONDS = 600
RATE_LIMIT_MAX_SUBMISSIONS = 5
MIN_FORM_FILL_SECONDS = 2


def _get_client_ip(request):
    forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if forwarded:
        return forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


def _build_quote_whatsapp_message(quote) -> str:
    """Genera un mensaje estructurado y seguro para WhatsApp con los datos de la cotización."""
    lines = [
        'Hola Gushi-Ko, preparé una solicitud de cotización desde el sitio web:',
        '',
        f'*Nombre:* {quote.name}',
    ]
    if quote.company:
        lines.append(f'*Empresa:* {quote.company}')
    lines.append(f'*Servicio:* {quote.get_service_interest_display()}')
    lines.append(f'*Tipo de proyecto:* {quote.project_type}')
    if quote.estimated_budget:
        lines.append(f'*Presupuesto estimado:* {quote.estimated_budget}')
    if quote.estimated_timeline:
        lines.append(f'*Plazo estimado:* {quote.estimated_timeline}')
    if quote.email:
        lines.append(f'*Correo:* {quote.email}')
    if quote.phone:
        lines.append(f'*Teléfono:* {quote.phone}')
    lines.extend([
        '',
        '*Descripción de la necesidad:*',
        quote.description,
    ])
    return '\n'.join(lines)


def contact_quote(request):
    """Vista de contacto y sistema de cotizaciones con resumen y enlace WhatsApp."""
    initial = {}
    preselected_service = request.GET.get('servicio', '').strip()
    if preselected_service:
        initial['service_interest'] = preselected_service

    rate_limit_error = None
    quote_summary = None
    whatsapp_url = None

    if request.method == 'POST':
        now = time.time()
        submissions = request.session.get('quote_submissions', [])
        submissions = [ts for ts in submissions if now - ts < RATE_LIMIT_WINDOW_SECONDS]

        rendered_at = request.session.get('quote_form_rendered_at')
        too_fast = rendered_at is not None and (now - float(rendered_at)) < MIN_FORM_FILL_SECONDS

        form = QuoteRequestForm(request.POST)

        if len(submissions) >= RATE_LIMIT_MAX_SUBMISSIONS:
            rate_limit_error = (
                'Has enviado varias solicitudes en pocos minutos. '
                'Por favor espera unos instantes o contáctanos directamente por WhatsApp.'
            )
        elif too_fast:
            rate_limit_error = (
                'No pudimos validar el tiempo de envío del formulario. '
                'Por favor revisa tus datos e inténtalo nuevamente.'
            )
        elif form.is_valid():
            quote = form.save(commit=False)
            quote.ip_address = _get_client_ip(request)
            whatsapp_message = _build_quote_whatsapp_message(quote)
            quote.whatsapp_message = whatsapp_message
            quote.save()

            submissions.append(now)
            request.session['quote_submissions'] = submissions
            request.session.modified = True

            whatsapp_url = build_whatsapp_url(whatsapp_message)
            quote_summary = quote
            logger.info('Nueva solicitud de cotización #%s (%s)', quote.pk, quote.service_interest)
            form = QuoteRequestForm(initial=initial)
    else:
        request.session['quote_form_rendered_at'] = time.time()
        form = QuoteRequestForm(initial=initial)

    return render(
        request,
        'quotes/contact.html',
        {
            'form': form,
            'rate_limit_error': rate_limit_error,
            'quote_summary': quote_summary,
            'whatsapp_url': whatsapp_url,
        },
    )
