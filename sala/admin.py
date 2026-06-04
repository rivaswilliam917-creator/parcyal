from django.contrib import admin
from .models import Perfil, UsuarioSala, RegistroAcceso

@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

@admin.register(UsuarioSala)
class UsuarioSalaAdmin(admin.ModelAdmin):
    list_display = ('id_usuario', 'documento', 'nombre_completo', 'perfil')
    search_fields = ('documento', 'nombre_completo')
    list_filter = ('perfil',)

@admin.register(RegistroAcceso)
class RegistroAccesoAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'actividad', 'fecha_ingreso', 'fecha_salida', 'estado')
    search_fields = ('usuario__nombre_completo', 'usuario__documento', 'actividad')
    list_filter = ('estado', 'fecha_ingreso')
    ordering = ('-fecha_ingreso',)