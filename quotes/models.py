from django.db import models


class QuoteRequest(models.Model):
    """Registro de solicitudes de cotización enviadas desde /contacto/."""

    SERVICE_CHOICES = [
        ('desarrollo-web', 'Desarrollo de páginas web'),
        ('sistemas-a-medida', 'Sistemas y aplicaciones a medida'),
        ('mantencion-web', 'Mantenimiento y soporte web'),
        ('redes-sociales', 'Gestión de redes sociales'),
        ('otro', 'Otro requerimiento digital'),
    ]

    STATUS_CHOICES = [
        ('nuevo', 'Nuevo'),
        ('revisado', 'Revisado'),
        ('respondido', 'Respondido'),
        ('archivado', 'Archivado'),
    ]

    name = models.CharField('Nombre', max_length=120)
    company = models.CharField('Empresa', max_length=150, blank=True)
    email = models.EmailField('Correo electrónico', blank=True)
    phone = models.CharField('Número de contacto', max_length=40, blank=True)
    service_interest = models.CharField(
        'Servicio de interés',
        max_length=40,
        choices=SERVICE_CHOICES,
    )
    project_type = models.CharField('Tipo de proyecto', max_length=120)
    estimated_budget = models.CharField('Presupuesto estimado', max_length=80, blank=True)
    estimated_timeline = models.CharField('Plazo estimado', max_length=80, blank=True)
    description = models.TextField('Descripción de la necesidad')
    data_consent = models.BooleanField('Consentimiento de tratamiento de datos', default=False)
    whatsapp_message = models.TextField('Mensaje generado para WhatsApp', blank=True)
    ip_address = models.GenericIPAddressField('Dirección IP', blank=True, null=True)
    status = models.CharField('Estado', max_length=20, choices=STATUS_CHOICES, default='nuevo')
    created_at = models.DateTimeField('Fecha de creación', auto_now_add=True)

    class Meta:
        verbose_name = 'Solicitud de cotización'
        verbose_name_plural = 'Solicitudes de cotización'
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.name} — {self.get_service_interest_display()} ({self.created_at:%Y-%m-%d})'
