from django.contrib.admin import ModelAdmin, register, TabularInline, StackedInline
from django.contrib import admin
from .models import *


@register(Grupo)
class GrupoAdmin(ModelAdmin):
    list_display = ('nombre', 'descripcion',)
    search_fields = ['nombre']
    ordering = ['nombre']


@register(Permiso)
class PermisoAdmin(ModelAdmin):
    pass


@register(Persona)
class PersonaAdmin(ModelAdmin):
    list_display = ('nombres', 'apellidos', 'celular')
    search_fields = ['nombres', 'apellidos', ]
    ordering = ['apellidos', 'nombres']


@register(GrupoPersona)
class GrupoPersonaAdmin(ModelAdmin):
    list_display = ('grupo', 'persona')
    search_fields = ['grupo', ]
    ordering = ['grupo', ]
    list_filter = ['grupo']


@register(Planilla)
class PlanillaAdmin(ModelAdmin):
    list_display = ('fecha', 'descripcion', 'ubicacion', 'grupo', 'min_tolerancia', 'hora_ingreso', 'hora_salida')
    search_fields = ['fecha', 'grupo', 'ubicacion', 'descripcion']
    ordering = ['fecha', 'ubicacion']
    fieldsets = [
        ('Fecha', {'fields': [('fecha', 'min_tolerancia')]}),
        ('Ubicacion', {'fields': [('descripcion',), ('ubicacion'), ('grupo')]}),
        ('Ingreso/Salida', {'fields': [('hora_ingreso', 'hora_salida')]}),
    ]


@register(PlanillaDetalle)
class PlanillaDetalleAdmin(ModelAdmin):
    list_display = ('planilla', 'hora_ingreso', 'hora_salida', 'estado', 'persona', 'permiso')
    search_fields = ['persona', 'planilla']
    ordering = ['planilla', 'persona']
    list_filter = ['planilla']
    exclude = ('update_at',)


admin.site.site_header = "Control de asistencia"
admin.site.site_title = "Control de asistencia"
admin.site.index_title = "Bienvenido al Control de asistencia"
