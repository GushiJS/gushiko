from django.core.management.base import BaseCommand
from services.models import Service
from portfolio.models import Project


class Command(BaseCommand):
    help = 'Carga los servicios oficiales de Gushi-Ko y el portafolio inicial.'

    def handle(self, *args, **options):
        services_data = [
            {
                'slug': 'desarrollo-web',
                'name': 'Desarrollo de páginas web',
                'category': 'web',
                'display_order': 1,
                'short_description': (
                    'Sitios web corporativos, páginas profesionales y catálogos digitales '
                    'rápidos, adaptables y preparados para crecer.'
                ),
                'description': (
                    'Diseñamos y desarrollamos páginas web pensadas para comunicar con claridad '
                    'el valor de tu negocio. Cada sitio se construye con HTML semántico, '
                    'arquitectura limpia, diseño adaptable a móviles, tabletas y computadores, '
                    'optimización de rendimiento y SEO técnico.'
                ),
                'whatsapp_message': (
                    'Hola, estoy interesado/a en contratar el servicio de desarrollo web de Gushi-Ko. '
                    'Me gustaría recibir información y una cotización'
                ),
                'features': [
                    'Sitios web corporativos multipágina',
                    'Páginas para profesionales y emprendedores',
                    'Catálogos digitales administrables',
                    'Formularios y funcionalidades personalizadas',
                    'Integración directa con WhatsApp',
                    'Diseño adaptable a móviles, tabletas y computadores',
                    'Optimización de rendimiento, SEO técnico y accesibilidad',
                    'Integración con bases de datos y paneles administrativos cuando corresponda',
                ],
                'benefits': [
                    {
                        'title': 'Arquitectura escalable',
                        'description': 'Base técnica preparada para sumar nuevas secciones, catálogos o módulos sin rehacer el sitio.',
                    },
                    {
                        'title': 'Experiencia móvil cuidada',
                        'description': 'Navegación cómoda, tiempos de carga ligeros y lectura clara en cualquier pantalla.',
                    },
                    {
                        'title': 'Autonomía de gestión',
                        'description': 'Cuando el proyecto lo requiere, integramos paneles administrativos para actualizar contenido fácilmente.',
                    },
                ],
                'process_steps': [
                    {'step': '01', 'title': 'Levantamiento y estructura', 'description': 'Definimos objetivos, audiencia, mapa de páginas y contenidos clave.'},
                    {'step': '02', 'title': 'Diseño de interfaz', 'description': 'Construimos la propuesta visual alineada a tu marca con foco en claridad y conversión.'},
                    {'step': '03', 'title': 'Desarrollo e integraciones', 'description': 'Implementamos el sitio en Django, formularios, WhatsApp y optimización técnica.'},
                    {'step': '04', 'title': 'Pruebas y lanzamiento', 'description': 'Verificamos rendimiento, accesibilidad, SEO base y publicación en producción.'},
                ],
            },
            {
                'slug': 'sistemas-a-medida',
                'name': 'Sistemas y aplicaciones a medida',
                'category': 'sistemas',
                'display_order': 2,
                'short_description': (
                    'Plataformas web, paneles administrativos y sistemas de gestión diseñados '
                    'específicamente para los procesos de tu empresa.'
                ),
                'description': (
                    'Cuando las herramientas genéricas no se ajustan a tu operación, desarrollamos '
                    'sistemas web a medida en Python y Django conectados a bases de datos seguras. '
                    'Cada solución se diseña según las necesidades reales de tu negocio, '
                    'priorizando orden operativo, control de acceso y facilidad de uso.'
                ),
                'whatsapp_message': (
                    'Hola, necesito desarrollar un sistema a medida para mi negocio. '
                    'Quisiera conversar sobre los requisitos y recibir una cotización'
                ),
                'features': [
                    'Sistemas de gestión interna y operativa',
                    'Paneles administrativos con roles y permisos',
                    'Automatización de tareas repetitivas',
                    'Gestión de solicitudes, clientes y registros',
                    'Sistemas conectados a bases de datos PostgreSQL',
                    'Aplicaciones web adaptadas a los procesos del cliente',
                ],
                'benefits': [
                    {
                        'title': 'Ajuste exacto al proceso',
                        'description': 'El software se adapta a tu forma de trabajar, evitando planillas dispersas y pasos innecesarios.',
                    },
                    {
                        'title': 'Seguridad y trazabilidad',
                        'description': 'Control de acceso autenticado, validaciones robustas y registro ordenado de información.',
                    },
                    {
                        'title': 'Crecimiento por etapas',
                        'description': 'Podemos iniciar con un núcleo funcional sólido e incorporar nuevos módulos a medida que tu operación crece.',
                    },
                ],
                'process_steps': [
                    {'step': '01', 'title': 'Análisis de procesos', 'description': 'Mapeamos flujos actuales, roles de usuario y requerimientos funcionales.'},
                    {'step': '02', 'title': 'Arquitectura y datos', 'description': 'Diseñamos el modelo de base de datos, permisos y vistas del sistema.'},
                    {'step': '03', 'title': 'Construcción iterativa', 'description': 'Desarrollamos módulos funcionales con validaciones y pruebas continuas.'},
                    {'step': '04', 'title': 'Despliegue y acompañamiento', 'description': 'Ponemos el sistema en marcha y acompañamos la adopción inicial.'},
                ],
            },
            {
                'slug': 'mantencion-web',
                'name': 'Mantenimiento y soporte web',
                'category': 'mantencion',
                'display_order': 3,
                'short_description': (
                    'Actualizaciones, revisión de errores, mejoras de rendimiento y respaldo '
                    'técnico continuo según el plan contratado.'
                ),
                'description': (
                    'Un sitio web necesita cuidado técnico para mantenerse estable, rápido y seguro '
                    'con el paso del tiempo. Ofrecemos soporte y mantenimiento adaptado al alcance, '
                    'tiempos de respuesta y necesidades definidas en el plan contratado.'
                ),
                'whatsapp_message': 'Hola, necesito información sobre los planes de mantenimiento web de Gushi-Ko',
                'features': [
                    'Actualizaciones técnicas y correcciones',
                    'Revisión y diagnóstico de errores',
                    'Mejoras progresivas de rendimiento',
                    'Revisión preventiva de seguridad',
                    'Respaldos periódicos cuando estén incluidos en el plan contratado',
                    'Soporte y pequeñas mejoras según el alcance acordado',
                ],
                'benefits': [
                    {
                        'title': 'Continuidad operativa',
                        'description': 'Menos interrupciones y detección temprana de fallos antes de que afecten a tus visitantes.',
                    },
                    {
                        'title': 'Alcance transparente',
                        'description': 'Tiempos de respuesta, tareas incluidas y costos definidos claramente según el plan elegido.',
                    },
                    {
                        'title': 'Evolución controlada',
                        'description': 'Ajustes puntuales de contenido, formularios o interfaz sin contratar un desarrollo desde cero.',
                    },
                ],
                'process_steps': [
                    {'step': '01', 'title': 'Diagnóstico inicial', 'description': 'Revisamos el estado técnico actual de tu sitio, dependencias y puntos críticos.'},
                    {'step': '02', 'title': 'Definición de plan', 'description': 'Acordamos alcance, frecuencia de revisiones, respaldos y tiempos de respuesta.'},
                    {'step': '03', 'title': 'Monitoreo y ajustes', 'description': 'Ejecutamos actualizaciones, correcciones y mejoras dentro del alcance.'},
                    {'step': '04', 'title': 'Reporte claro', 'description': 'Informamos las acciones realizadas y recomendaciones técnicas cuando correspondan.'},
                ],
            },
            {
                'slug': 'redes-sociales',
                'name': 'Mantención y gestión de redes sociales',
                'category': 'redes',
                'display_order': 4,
                'short_description': (
                    'Planificación editorial, diseño de publicaciones, edición de Reels e historias '
                    'alineadas con la identidad visual de tu marca.'
                ),
                'description': (
                    'Ayudamos a mantener una presencia digital constante y coherente en Instagram y '
                    'otras plataformas acordadas. Trabajamos con planificación de contenido, diseño '
                    'gráfico adaptado a tu identidad de marca y organización de calendario editorial, '
                    'siempre con expectativas transparentes y sin promesas irreales.'
                ),
                'whatsapp_message': 'Hola, estoy interesado/a en contratar el servicio de gestión de redes sociales de Gushi-Ko',
                'features': [
                    'Planificación mensual de contenido',
                    'Diseño de publicaciones estáticas y carruseles',
                    'Edición de Reels con ritmo y subtítulos',
                    'Creación de historias alineadas a tu marca',
                    'Organización de calendario editorial',
                    'Adaptación gráfica a la identidad visual de la empresa',
                    'Apoyo en la gestión de Instagram y plataformas acordadas',
                ],
                'benefits': [
                    {
                        'title': 'Coherencia visual',
                        'description': 'Cada pieza respeta tipografías, colores y tono de tu empresa para proyectar profesionalismo.',
                    },
                    {
                        'title': 'Orden y constancia',
                        'description': 'Calendario editorial estructurado para evitar improvisaciones de último momento.',
                    },
                    {
                        'title': 'Comunicación realista',
                        'description': 'Trabajo enfocado en calidad visual y consistencia, sin prometer cifras garantizadas de seguidores o ventas.',
                    },
                ],
                'process_steps': [
                    {'step': '01', 'title': 'Brief de marca', 'description': 'Revisamos identidad visual, público objetivo y plataformas prioritarias.'},
                    {'step': '02', 'title': 'Calendario editorial', 'description': 'Proponemos líneas de contenido y fechas de publicación para aprobación.'},
                    {'step': '03', 'title': 'Producción visual', 'description': 'Diseñamos piezas gráficas, historias y edición de Reels.'},
                    {'step': '04', 'title': 'Publicación y seguimiento', 'description': 'Organizamos las entregas y ajustamos el enfoque según el aprendizaje de cada ciclo.'},
                ],
            },
        ]

        for item in services_data:
            Service.objects.update_or_create(slug=item['slug'], defaults=item)

        projects_data = [
            {
                'slug': 'protea-consultoria',
                'name': 'Protea Consultoría',
                'category': 'sistemas',
                'client_name': 'Protea Consultoría',
                'short_description': (
                    'Sistema de gestión desarrollado para apoyar los procesos operativos '
                    'y presencia digital de Protea Consultoría.'
                ),
                'description': (
                    'Proyecto destacado vinculado al sistema de gestión desarrollado para Protea Consultoría. '
                    'Diseñado con foco en orden operativo, claridad de interfaz y soporte a la gestión '
                    'profesional de la consultora.'
                ),
                'mockup_type': 'system',
                'tags': ['Sistema de gestión', 'Python / Django', 'Panel administrativo'],
                'external_url': 'https://www.protea.cl/',
                'is_demo': False,
                'is_featured': True,
                'display_order': 1,
                'is_published': True,
            },
            {
                'slug': 'demo-corporativo-arquitectura',
                'name': 'Sitio Corporativo Modular',
                'category': 'desarrollo-web',
                'client_name': 'Proyecto conceptual / Demostración',
                'short_description': (
                    'Demostración de arquitectura web multipágina para estudios profesionales '
                    'con catálogo de servicios e integración de cotizaciones.'
                ),
                'description': (
                    'Muestra conceptual de un sitio corporativo desarrollado en Django con foco en '
                    'velocidad de carga, jerarquía tipográfica editorial y flujos directos hacia WhatsApp.'
                ),
                'mockup_type': 'web',
                'tags': ['Demostración', 'Django', 'Diseño adaptable'],
                'external_url': '',
                'is_demo': True,
                'is_featured': False,
                'display_order': 2,
                'is_published': True,
            },
            {
                'slug': 'demo-identidad-redes',
                'name': 'Sistema Visual para Redes Sociales',
                'category': 'redes-sociales',
                'client_name': 'Proyecto conceptual / Demostración',
                'short_description': (
                    'Demostración de grilla editorial, carruseles informativos e historias '
                    'diseñadas bajo una identidad de marca consistente.'
                ),
                'description': (
                    'Muestra conceptual de planificación mensual y sistema gráfico para Instagram, '
                    'incluyendo plantillas modulares, historias y estructura de calendario editorial.'
                ),
                'mockup_type': 'social',
                'tags': ['Demostración', 'Calendario editorial', 'Diseño de marca'],
                'external_url': '',
                'is_demo': True,
                'is_featured': False,
                'display_order': 3,
                'is_published': True,
            },
        ]

        for proj in projects_data:
            Project.objects.update_or_create(slug=proj['slug'], defaults=proj)

        self.stdout.write(self.style.SUCCESS('Datos iniciales de Gushi-Ko cargados correctamente.'))
