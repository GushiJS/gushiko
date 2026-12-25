from django.shortcuts import render
from django.views.decorators.http import require_GET
from .models import Project


@require_GET
def project_list(request):
    """Galería de portafolio con filtros por categoría."""
    projects = Project.objects.filter(is_published=True).order_by(
        'display_order', '-is_featured', '-created_at'
    )
    featured_project = projects.filter(is_featured=True).first()
    categories = Project.CATEGORY_CHOICES
    return render(
        request,
        'portfolio/project_list.html',
        {
            'projects': projects,
            'featured_project': featured_project,
            'categories': categories,
        },
    )
