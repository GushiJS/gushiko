from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET
from services.models import Service
from portfolio.models import Project


@require_GET
def home(request):
    """Página de inicio corporativa de Gushi-Ko."""
    services = Service.objects.filter(is_published=True).order_by('display_order', 'id')
    featured_project = (
        Project.objects.filter(is_published=True, is_featured=True).first()
        or Project.objects.filter(is_published=True).first()
    )
    other_projects = (
        Project.objects.filter(is_published=True)
        .exclude(pk=featured_project.pk if featured_project else None)[:2]
    )
    return render(
        request,
        'core/home.html',
        {
            'services': services,
            'featured_project': featured_project,
            'other_projects': other_projects,
        },
    )


@require_GET
def about(request):
    """Página Nosotros con enfoque de trabajo y valores de marca."""
    return render(request, 'core/about.html')


@require_GET
def privacy(request):
    """Política de privacidad y tratamiento de datos de cotizaciones."""
    return render(request, 'core/privacy.html')


@require_GET
def robots_txt(request):
    """Archivo robots.txt dinámico con referencia al sitemap."""
    sitemap_url = request.build_absolute_uri('/sitemap.xml')
    lines = [
        'User-agent: *',
        'Allow: /',
        'Disallow: /admin/',
        f'Sitemap: {sitemap_url}',
    ]
    return HttpResponse('\n'.join(lines), content_type='text/plain; charset=utf-8')


def custom_404(request, exception):
    """Vista personalizada para error 404."""
    return render(request, '404.html', status=404)
