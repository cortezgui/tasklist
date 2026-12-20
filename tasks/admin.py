from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['nome', 'criado_em']
    list_filter = ['criado_em']
    search_fields = ['nome']
