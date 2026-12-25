from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from services.models import Service


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'monthly'

    def items(self):
        return ['core:home', 'services:list', 'portfolio:list', 'core:about', 'quotes:contact', 'core:privacy']

    def location(self, item):
        return reverse(item)


class ServiceSitemap(Sitemap):
    priority = 0.9
    changefreq = 'monthly'

    def items(self):
        return Service.objects.filter(is_published=True)

    def lastmod(self, obj):
        return obj.updated_at
