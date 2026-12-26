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
    cover_image_url = models.URLField(
        'URL de imagen de portada (alternativa)',
        blank=True,
        help_text='Úsala si no subes un archivo de imagen directamente.',
    )
    mobile_image = models.ImageField(
        'Captura móvil secundaria',
        upload_to='portfolio/mobile/',
        blank=True,
        null=True,
    )
    is_long_screenshot = models.BooleanField(
        'Captura de página completa (scroll al pasar cursor)',
        default=False,
        help_text='Actívalo solo si la imagen subida es una captura vertical larga de la página.',
    )
    accent_bg = models.CharField(
        'Color de fondo complementario',
        max_length=20,
        blank=True,
        default='#F5F6F4',
    )
    mockup_type = models.CharField(
        'Tipo de vista previa',
        max_length=20,
        choices=MOCKUP_CHOICES,
        default='web',
    )
    tags = models.JSONField('Etiquetas técnicas', default=list, blank=True)
    external_url = models.URLField('URL externa del proyecto', blank=True)
    case_study_url = models.URLField(
        'URL caso de estudio',
        blank=True,
        help_text='Solo completar si existe un caso de estudio real publicado.',
    )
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

    def get_cover_src(self) -> str:
        """Devuelve la URL de la portada real (archivo subido o URL configurada)."""
        if self.cover_image:
            return self.cover_image.url
        if self.cover_image_url:
            return self.cover_image_url
        return ''

    def get_similar_whatsapp_url(self) -> str:
        message = (
            f'Hola, vi el proyecto "{self.name}" en el portafolio de Gushi-Ko '
            'y me gustaría cotizar una solución similar.'
        )
        return build_whatsapp_url(message)
