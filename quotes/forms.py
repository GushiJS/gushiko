from django import forms
from .models import QuoteRequest


class QuoteRequestForm(forms.ModelForm):
    """Formulario de solicitud de cotización con validación y protección anti-spam."""

    BUDGET_CHOICES = [
        ('', 'Prefiero conversarlo / Por definir'),
        ('Menos de $300.000 CLP', 'Menos de $300.000 CLP'),
        ('$300.000 – $700.000 CLP', '$300.000 – $700.000 CLP'),
        ('$700.000 – $1.500.000 CLP', '$700.000 – $1.500.000 CLP'),
        ('Más de $1.500.000 CLP', 'Más de $1.500.000 CLP'),
    ]

    TIMELINE_CHOICES = [
        ('', 'Flexible / Por definir'),
        ('Lo antes posible (2 a 4 semanas)', 'Lo antes posible (2 a 4 semanas)'),
        ('1 a 2 meses', '1 a 2 meses'),
        ('Más de 2 meses', 'Más de 2 meses'),
    ]

    # Campo trampa anti-spam (debe permanecer vacío)
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'tabindex': '-1', 'autocomplete': 'off'}),
        label='Sitio web',
    )

    estimated_budget = forms.ChoiceField(
        required=False,
        choices=BUDGET_CHOICES,
        label='Presupuesto estimado',
        widget=forms.Select(attrs={'class': 'select'}),
    )

    estimated_timeline = forms.ChoiceField(
        required=False,
        choices=TIMELINE_CHOICES,
        label='Plazo estimado',
        widget=forms.Select(attrs={'class': 'select'}),
    )

    project_type = forms.CharField(
        max_length=120,
        label='Tipo de proyecto',
        widget=forms.Select(attrs={'class': 'select', 'data-project-type-select': 'true'}),
    )

    data_consent = forms.BooleanField(
        required=True,
        label=(
            'Autorizo a Gushi-Ko a almacenar esta solicitud para evaluar mi requerimiento '
            'conforme a la Política de Privacidad.'
        ),
    )

    class Meta:
        model = QuoteRequest
        fields = [
            'name',
            'company',
            'email',
            'phone',
            'service_interest',
            'project_type',
            'estimated_budget',
            'estimated_timeline',
            'description',
            'data_consent',
        ]
        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': 'input',
                    'placeholder': 'Tu nombre completo',
                    'autocomplete': 'name',
                }
            ),
            'company': forms.TextInput(
                attrs={
                    'class': 'input',
                    'placeholder': 'Nombre de tu empresa o proyecto (opcional)',
                    'autocomplete': 'organization',
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'input',
                    'placeholder': 'nombre@empresa.cl (opcional si usas WhatsApp)',
                    'autocomplete': 'email',
                }
            ),
            'phone': forms.TextInput(
                attrs={
                    'class': 'input',
                    'placeholder': '+56 9 ... (opcional)',
                    'autocomplete': 'tel',
                }
            ),
            'service_interest': forms.Select(
                attrs={'class': 'select', 'data-service-select': 'true'}
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'textarea',
                    'placeholder': (
                        'Cuéntanos brevemente qué necesitas construir, mejorar o gestionar, '
                        'qué problema buscas resolver y cualquier detalle relevante.'
                    ),
                }
            ),
        }

    def clean_website(self):
        value = self.cleaned_data.get('website', '').strip()
        if value:
            raise forms.ValidationError('Solicitud rechazada por validación de seguridad.')
        return value

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 2:
            raise forms.ValidationError('Por favor ingresa tu nombre.')
        return name

    def clean_description(self):
        description = self.cleaned_data.get('description', '').strip()
        if len(description) < 15:
            raise forms.ValidationError(
                'Por favor describe brevemente tu necesidad (al menos 15 caracteres).'
            )
        return description
