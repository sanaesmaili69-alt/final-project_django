from django.contrib import admin

# Register your models here.
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'organization',
        'team',
        'created_by',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'organization',
        'team',
    )

    search_fields = (
        'name',
        'description',
    )