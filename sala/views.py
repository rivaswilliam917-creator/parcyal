from django.shortcuts import render, redirect
from django.utils import timezone
from django.db.models import Q
from .models import Perfil, RegistroAcceso, UsuarioSala

# Punto 4: Procedimiento encapsulado para registrar de forma segura un ingreso
def procedimiento_registrar_ingreso(documento_user, nombre_user, perfil_name, actividad_text):
    # Obtener o crear el perfil
    perfil_obj, _ = Perfil.objects.get_or_create(nombre=perfil_name)
    
    usuario, created = UsuarioSala.objects.get_or_create(
        documento=documento_user,
        defaults={'nombre_completo': nombre_user, 'perfil': perfil_obj}
    )
    # Crea el registro de entrada a la sala
    RegistroAcceso.objects.create(
        usuario=usuario,
        actividad=actividad_text,
        estado='Activo'
    )

def vistas_algebra_relacional(request):
    hoy = timezone.now().date()

    # Procesar formulario de registro de entrada (Punto 1 del parcial)
    if request.method == 'POST':
        documento = request.POST.get('documento')
        nombre = request.POST.get('nombre_completo')
        perfil = request.POST.get('perfil')
        actividad = request.POST.get('actividad')
        
        if documento and nombre and perfil and actividad:
            # Invocamos nuestro procedimiento para almacenar los datos de forma limpia
            procedimiento_registrar_ingreso(documento, nombre, perfil, actividad)
            return redirect('consultas')

    # Listado para la administración de ingresos activos en interfaz (Punto 1)
    accesos_activos = RegistroAcceso.objects.filter(fecha_salida__isnull=True, estado='Activo').order_by('-fecha_ingreso')
    accesos_salidas = RegistroAcceso.objects.filter(fecha_salida__isnull=False, estado='Activo').order_by('-fecha_salida')

    # --- LÓGICA DE ÁLGEBRA RELACIONAL (Punto 2) ---
    usuarios_hoy = RegistroAcceso.objects.filter(fecha_ingreso__date=hoy).values_list('usuario_id', flat=True)
    
    # Usuarios de hoy con "Programación" exacta
    usuarios_programacion_exacta = RegistroAcceso.objects.filter(
        fecha_ingreso__date=hoy,
        actividad__iexact='Programación'
    ).values_list('usuario_id', flat=True)
    
    # Usuarios de hoy con cualquier actividad relacionada con programación
    usuarios_programacion_relacionada = RegistroAcceso.objects.filter(
        fecha_ingreso__date=hoy
    ).filter(
        Q(actividad__icontains='Programación') |
        Q(actividad__icontains='Clase de Programación') |
        Q(actividad__icontains='Laboratorio de Programación') |
        Q(actividad__icontains='Taller de Programación') |
        Q(actividad__icontains='Desarrollo de Proyectos') |
        Q(actividad__icontains='Revisión de Código')
    ).values_list('usuario_id', flat=True)

    # 2.a Programación: Usuarios de hoy con "Programación" exacta
    usuarios_union = UsuarioSala.objects.filter(id_usuario__in=usuarios_programacion_exacta)

    # 2.b Relacionado con Programación: Usuarios de hoy con cualquier actividad de programación
    usuarios_interseccion = UsuarioSala.objects.filter(id_usuario__in=usuarios_programacion_relacionada)

    # 2.c Diferencia: Usuarios que ingresaron HOY pero sin actividades de programación
    usuarios_diferencia_ids = set(usuarios_hoy) - set(usuarios_programacion_relacionada)
    usuarios_diferencia = UsuarioSala.objects.filter(id_usuario__in=usuarios_diferencia_ids)

    return render(request, 'sala/consultas.html', {
        'accesos_activos': accesos_activos,
        'accesos_salidas': accesos_salidas,
        'usuarios_union': usuarios_union,
        'usuarios_interseccion': usuarios_interseccion,
        'usuarios_diferencia': usuarios_diferencia,
    })

def registrar_salida_view(request, registro_id):
    # Punto 1: Marcar la salida del usuario actualizando el registro de acceso
    registro = RegistroAcceso.objects.filter(id=registro_id).first()
    if registro is not None:
        registro.fecha_salida = timezone.now()
        registro.save()
    return redirect('consultas')


def borrar_historial_salidas(request):
    if request.method == 'POST':
        RegistroAcceso.objects.filter(fecha_salida__isnull=False).delete()
    return redirect('consultas')