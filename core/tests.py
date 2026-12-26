from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from core.utils import build_whatsapp_url
from portfolio.models import Project
from quotes.models import QuoteRequest
from services.models import Service


class GushiKoSiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_gushiko')

    def test_all_public_routes_return_200(self):
        routes = [
            '/',
            '/servicios/',
            '/servicios/desarrollo-web/',
            '/servicios/sistemas-a-medida/',
            '/servicios/mantencion-web/',
            '/servicios/redes-sociales/',
            '/portafolio/',
            '/nosotros/',
            '/contacto/',
            '/privacidad/',
            '/sitemap.xml',
            '/robots.txt',
        ]
        for url in routes:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, f'Falló la ruta {url}')

    def test_protea_consultoria_in_portfolio_with_safe_external_link(self):
        response = self.client.get('/portafolio/')
        self.assertContains(response, 'Protea Consultoría')
        self.assertContains(response, 'https://www.protea.cl/')
        self.assertContains(response, 'rel="noopener noreferrer"')
        self.assertContains(response, 'device-laptop')

    def test_home_redesign_elements_present(self):
        response = self.client.get('/')
        self.assertContains(response, 'gushiko-intro')
        self.assertContains(response, 'gushiko_intro_seen')
        self.assertContains(response, 'Creamos soluciones digitales que')
        self.assertContains(response, 'Ver proyectos')
        self.assertContains(response, 'Hablemos de tu idea')
        self.assertContains(response, 'Hablemos de tu proyecto')
        self.assertContains(response, 'hero-browser')
        self.assertContains(response, 'Soporte y mantenimiento')
        self.assertContains(response, 'Soluciones digitales integrales para')
        self.assertContains(response, 'Mantenimiento y Soporte Web')
        self.assertContains(response, 'Gestión de Redes Sociales')
        self.assertContains(response, '¿Por qué trabajar con Gushi-Ko?')
        self.assertContains(response, 'Descubrimiento y planificación')
        self.assertContains(response, 'Publicación y soporte')

    def test_whatsapp_url_encoding_and_number(self):
        url = build_whatsapp_url('Hola, cotización con ñ y tildes!')
        self.assertTrue(url.startswith('https://wa.me/56972446332?text='))
        self.assertIn('cotizaci%C3%B3n', url)
        self.assertIn('%C3%B1', url)

    def test_service_detail_contains_contextual_whatsapp_link(self):
        response = self.client.get('/servicios/sistemas-a-medida/')
        self.assertContains(response, 'https://wa.me/56972446332?text=')
        self.assertContains(response, 'sistema%20a%20medida')

    def test_quote_form_requires_consent_and_saves_valid_request(self):
        # First GET to initialize session timestamp
        self.client.get('/contacto/')
        # Invalid without consent
        response = self.client.post(
            '/contacto/',
            {
                'name': 'Camila Rojas',
                'company': 'Taller Sur',
                'email': '',
                'phone': '+56912345678',
                'service_interest': 'desarrollo-web',
                'project_type': 'Sitio web corporativo',
                'estimated_budget': '$300.000 – $700.000 CLP',
                'estimated_timeline': '1 a 2 meses',
                'description': 'Necesitamos un sitio web corporativo rápido con formulario de contacto.',
                'data_consent': False,
            },
        )
        self.assertEqual(QuoteRequest.objects.count(), 0)
        self.assertEqual(response.status_code, 200)

        # Valid submission with consent (session timestamp cleared or >2s not triggered if we remove rendered_at or sleep)
        session = self.client.session
        session['quote_form_rendered_at'] = 0
        session.save()

        response = self.client.post(
            '/contacto/',
            {
                'name': 'Camila Rojas',
                'company': 'Taller Sur',
                'email': '',
                'phone': '+56912345678',
                'service_interest': 'desarrollo-web',
                'project_type': 'Sitio web corporativo',
                'estimated_budget': '$300.000 – $700.000 CLP',
                'estimated_timeline': '1 a 2 meses',
                'description': 'Necesitamos un sitio web corporativo rápido con formulario de contacto.',
                'data_consent': True,
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(QuoteRequest.objects.count(), 1)
        quote = QuoteRequest.objects.first()
        self.assertEqual(quote.name, 'Camila Rojas')
        self.assertContains(response, 'Tu solicitud quedó registrada para revisión')
        self.assertContains(response, 'https://wa.me/56972446332?text=')

    def test_quote_honeypot_blocks_spam(self):
        session = self.client.session
        session['quote_form_rendered_at'] = 0
        session.save()

        self.client.post(
            '/contacto/',
            {
                'website': 'http://spam.example.com',
                'name': 'Bot Spam',
                'service_interest': 'desarrollo-web',
                'project_type': 'Sitio web corporativo',
                'description': 'Mensaje automatizado de prueba con longitud suficiente.',
                'data_consent': True,
            },
        )
        self.assertEqual(QuoteRequest.objects.count(), 0)

    def test_admin_requires_authentication(self):
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin/login/', response.url)

    def test_custom_404_status(self):
        response = self.client.get('/ruta-inexistente-gushiko/')
        self.assertEqual(response.status_code, 404)
