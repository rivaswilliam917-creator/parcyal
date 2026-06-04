from django.db import models
from django.db.models import Q, F

class Perfil(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = 'perfiles'

    def __str__(self):
        return self.nombre

class UsuarioSala(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    documento = models.CharField(max_length=20, unique=True)
    nombre_completo = models.CharField(max_length=100, null=False, blank=False)
    perfil = models.ForeignKey(Perfil, on_delete=models.PROTECT, null=False)

    class Meta:
        db_table = 'usuarios'

    def __str__(self):
        return f"{self.nombre_completo} ({self.perfil})"

class RegistroAcceso(models.Model):
    ESTADOS = [
        ('Activo', 'Activo'),
        ('Inactivo', 'Inactivo'),
    ]
    
    usuario = models.ForeignKey(UsuarioSala, on_delete=models.CASCADE)
    actividad = models.CharField(max_length=200, null=False, blank=False)
    fecha_ingreso = models.DateTimeField(auto_now_add=True, null=False)
    fecha_salida = models.DateTimeField(null=True, blank=True)
    estado = models.CharField(max_length=10, choices=ESTADOS, default='Activo', null=False)

    class Meta:
        db_table = 'accesos'
        constraints = [
            # Restricción: La fecha de salida debe ser posterior o igual a la de ingreso (si existe)
            models.CheckConstraint(
                condition=Q(fecha_salida__gte=F('fecha_ingreso')) | Q(fecha_salida__isnull=True),
                name='check_fecha_salida_valida'
            ),
            # Restricción: Validación del estado
            models.CheckConstraint(
                condition=Q(estado__in=['Activo', 'Inactivo']),
                name='check_estado_valido'
            ),
        ]

    def __str__(self):
        return f"{self.usuario.nombre_completo} - {self.actividad}"