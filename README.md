# Gushi-Ko — Sitio Web Corporativo

Sitio web corporativo multipágina para **Gushi-Ko** desarrollado en **Python** y **Django**, con diseño editorial tecnológico, integración contextual con **WhatsApp**, sistema de cotizaciones con validación y protección anti-spam, portafolio administrable y preparación para **PostgreSQL** en producción.

## Arquitectura del proyecto

```text
Gushi-Ko/
├── config/          # Configuración Django (settings, urls, wsgi/asgi)
├── core/            # Páginas corporativas (Inicio, Nosotros, Privacidad, 404, Sitemap, Robots)
├── services/        # Catálogo y detalle de servicios administrables
├── portfolio/       # Galería de portafolio con filtros y caso Protea Consultoría
├── quotes/          # Sistema de cotizaciones, validaciones y generación de mensaje WhatsApp
├── static/          # CSS, JavaScript, logotipo e iconos (Space Grotesk + Inter)
├── templates/       # Plantillas HTML semánticas
├── media/           # Archivos multimedia subidos desde Django Admin
├── .env.example     # Plantilla de variables de entorno
└── requirements.txt # Dependencias Python
```

## Rutas principales

- `/` — Inicio
- `/servicios/` — Catálogo general de servicios
- `/servicios/desarrollo-web/` — Desarrollo de páginas web
- `/servicios/sistemas-a-medida/` — Sistemas y aplicaciones a medida
- `/servicios/mantencion-web/` — Mantenimiento y soporte web
- `/servicios/redes-sociales/` — Mantención y gestión de redes sociales
- `/portafolio/` — Portafolio de proyectos (incluye enlace seguro a `https://www.protea.cl/`)
- `/nosotros/` — Enfoque de trabajo y valores de marca
- `/contacto/` — Formulario de cotizaciones e integración con WhatsApp
- `/privacidad/` — Política de privacidad
- `/sitemap.xml` y `/robots.txt`
- `/admin/` — Panel administrativo protegido de Django

## Instalación local

1. Crear y activar entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Configurar variables de entorno copiando `.env.example` a `.env`:
   - Para pruebas locales rápidas sin PostgreSQL local, `DB_ENGINE=sqlite3` y `DJANGO_DEBUG=True`.
   - Para entorno con PostgreSQL, configura `DB_ENGINE=postgresql`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` y `DB_PORT`.

3. Ejecutar migraciones, cargar datos iniciales y crear superusuario:

```powershell
python manage.py migrate
python manage.py seed_gushiko
python manage.py createsuperuser
```

4. Iniciar el servidor de desarrollo:

```powershell
python manage.py runserver
```

## Pruebas automatizadas

```powershell
python manage.py check
python manage.py test
```

## Despliegue en producción (PostgreSQL + Gunicorn + WhiteNoise)

1. Configura `.env` con:
   - `DJANGO_DEBUG=False`
   - `DJANGO_SECRET_KEY` aleatoria y segura
   - `DJANGO_ALLOWED_HOSTS` con tu dominio real
   - `DJANGO_CSRF_TRUSTED_ORIGINS` con `https://tudominio.cl`
   - `DB_ENGINE=postgresql` y credenciales de PostgreSQL
   - `SECURE_SSL_REDIRECT=True`
2. Recolecta archivos estáticos y aplica migraciones:

```bash
python manage.py migrate
python manage.py seed_gushiko
python manage.py collectstatic --noinput
```

3. Ejecuta con Gunicorn detrás de Nginx/Caddy con HTTPS:

```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3
```
