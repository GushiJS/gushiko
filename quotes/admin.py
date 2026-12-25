from django.contrib import admin
from .models import QuoteRequest


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'company',
        'service_interest',
        'project_type',
        'status',
        'data_consent',
        'created_at',
    )
    list_filter = ('service_interest', 'status', 'data_consent', 'created_at')
    list_editable = ('status',)
    search_fields = ('name', 'company', 'email', 'phone', 'description')
    readonly_fields = (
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
        'whatsapp_message',
        'ip_address',
        'created_at',
    )
    ordering = ('-created_at',)

    def has_add_permission(self, request):
        return False
