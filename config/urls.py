from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from core.sitemaps import ServiceSitemap, StaticViewSitemap

sitemaps = {
    'static': StaticViewSitemap,
    'services': ServiceSitemap,
}

handler404 = 'core.views.custom_404'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('', include('core.urls')),
    path('servicios/', include('services.urls')),
    path('portafolio/', include('portfolio.urls')),
    path('contacto/', include('quotes.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
