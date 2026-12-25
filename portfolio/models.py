from django.db import models
from core.utils import build_whatsapp_url


class Project(models.Model):
    """Modelo administrable para proyectos del portafolio de Gushi-Ko."""

    CATEGORY_CHOICES = [
        ('desarrollo-web', 'Desarrollo Web'),
        ('sistemas', 'Sistemas a Medida'),
        ('redes-sociales', 'Diseño y Redes Sociales'),
    ]

    MOCKUP_CHOICES = [
        ('web', 'Sitio Web'),
        ('system', 'Sistema / Panel'),
        ('social', 'Redes Sociales'),
    ]

    name = models.CharField('Nombre', max_length=160)
    slug = models.SlugField('Slug', max_length=160, unique=True)
    category = models.CharField('Categoría', max_length=40, choices=CATEGORY_CHOICES)
    client_name = models.CharField('Cliente o contexto', max_length=120, blank=True)
    short_description = models.CharField('Resumen breve', max_length=280)
    description = models.TextField('Descripción')
    cover_image = models.ImageField(
        'Imagen de portada',
        upload_to='portfolio/',
        blank=True,
        null=True,
    )
    mockup_type = models.CharField(
        'Tipo de vista previa',
        max_length=20,
        choices=MOCKUP_CHOICES,
        default='web',
    )
    tags = models.JSONField('Etiquetas técnicas', default=list, blank=True)
    external_url = models.URLField('URL externa del proyecto', blank=True)
    is_demo = models.BooleanField(
        'Es proyecto demostrativo / conceptual',
        default=False,
        help_text='Marca esta opción si es una muestra conceptual y no un proyecto de cliente publicado.',
    )
    is_featured = models.BooleanField('Destacado', default=False)
    display_order = models.PositiveIntegerField('Orden de visualización', default=0)
    is_published = models.BooleanField('Publicado', default=True)
    created_at = models.DateTimeField('Fecha de creación', auto_now_add=True)

    class Meta:
        verbose_name = 'Proyecto'
        verbose_name_plural = 'Proyectos'
        ordering = ['display_order', '-is_featured', '-created_at']

    def __str__(self) -> str:
        return self.name

    def get_similar_whatsapp_url(self) -> str:
        message = (
            f'Hola, vi el proyecto "{self.name}" en el portafolio de Gushi-Ko '
            'y me gustaría cotizar una solución similar.'
        )
        return build_whatsapp_url(message)
