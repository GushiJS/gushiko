from django.db import models
from django.urls import reverse
from core.utils import build_whatsapp_url, WHATSAPP_MESSAGES


class Service(models.Model):
    """Modelo administrable para los servicios digitales de Gushi-Ko."""

    CATEGORY_CHOICES = [
        ('web', 'Desarrollo Web'),
        ('sistemas', 'Sistemas a Medida'),
        ('mantencion', 'Mantenimiento Web'),
        ('redes', 'Redes Sociales'),
    ]

    name = models.CharField('Nombre', max_length=150)
    slug = models.SlugField('Slug', max_length=150, unique=True)
    category = models.CharField('Categoría', max_length=30, choices=CATEGORY_CHOICES)
    short_description = models.TextField('Descripción breve', max_length=360)
    description = models.TextField('Descripción completa')
    cover_image = models.ImageField(
        'Imagen de portada',
        upload_to='services/',
        blank=True,
        null=True,
    )
    whatsapp_message = models.TextField(
        'Mensaje predefinido de WhatsApp',
        blank=True,
        help_text='Si se deja vacío, se usará el mensaje contextual por defecto.',
    )
    features = models.JSONField('Funcionalidades incluidas', default=list, blank=True)
    benefits = models.JSONField('Beneficios', default=list, blank=True)
    process_steps = models.JSONField('Etapas del proceso', default=list, blank=True)
    display_order = models.PositiveIntegerField('Orden de visualización', default=0)
    is_published = models.BooleanField('Publicado', default=True)
    created_at = models.DateTimeField('Fecha de creación', auto_now_add=True)
    updated_at = models.DateTimeField('Última actualización', auto_now=True)

    class Meta:
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'
        ordering = ['display_order', 'id']

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse('services:detail', kwargs={'slug': self.slug})

    def get_whatsapp_url(self) -> str:
        msg = self.whatsapp_message.strip() or WHATSAPP_MESSAGES.get(
            self.slug, WHATSAPP_MESSAGES['general']
        )
        return build_whatsapp_url(msg)
