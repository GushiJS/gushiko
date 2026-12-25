from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_GET
from .models import Service


@require_GET
def service_list(request):
    """Catálogo general de servicios de Gushi-Ko."""
    services = Service.objects.filter(is_published=True).order_by('display_order', 'id')
    return render(request, 'services/service_list.html', {'services': services})


@require_GET
def service_detail(request, slug):
    """Vista individual de cada servicio con detalle, beneficios, proceso y WhatsApp contextual."""
    service = get_object_or_404(Service, slug=slug, is_published=True)
    other_services = (
        Service.objects.filter(is_published=True)
        .exclude(pk=service.pk)
        .order_by('display_order', 'id')
    )
    return render(
        request,
        'services/service_detail.html',
        {
            'service': service,
            'other_services': other_services,
        },
    )
