from django.urls import path
from . import views

urlpatterns = [
    # Pantalla principal unificada (Panel de control + Álgebra Relacional)
    path('', views.vistas_algebra_relacional, name='home'),
    path('consultas/', views.vistas_algebra_relacional, name='consultas'),
    
    # URL dinámica para procesar las salidas mediante ID
    path('salida/<int:registro_id>/', views.registrar_salida_view, name='registrar_salida'),
    path('historial/borrar/', views.borrar_historial_salidas, name='borrar_historial_salidas'),
]