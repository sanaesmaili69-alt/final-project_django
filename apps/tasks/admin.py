from django.contrib import admin

# Register your models here.
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'organization',
        'project',
        'team',
        'assigned_to',
        'priority',
        'status',
        'due_date',
    )

    list_filter = (
        'organization',
        'project',
        'team',
        'priority',
        'status',
    )

    search_fields = (
        'title',
        'description',
    )

    ordering = ('-created_at',)