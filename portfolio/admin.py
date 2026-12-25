from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'is_featured',
        'is_demo',
        'display_order',
        'is_published',
        'created_at',
    )
    list_filter = ('category', 'is_published', 'is_featured', 'is_demo')
    list_editable = ('display_order', 'is_published', 'is_featured')
    search_fields = ('name', 'client_name', 'short_description', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at',)
    ordering = ('display_order', '-is_featured', '-created_at')
