from django.db import models
from datetime import datetime


class Grupo(models.Model):
    nombre = models.CharField(unique=True, max_length=25)
    descripcion = models.CharField(max_length=75, blank=True, null=True)

    def __str__(self):
        return "%s" % (self.nombre)

    class Meta:
        managed = False
        db_table = 'grupo'


class GrupoPersona(models.Model):
    grupo = models.ForeignKey(Grupo, on_delete=models.CASCADE)
    persona = models.ForeignKey('Persona', models.DO_NOTHING)

    def __str__(self):
        return "%s" % (self.grupo)

    class Meta:
        managed = False
        db_table = 'grupo_persona'
        unique_together = (('grupo', 'persona'),)


class Permiso(models.Model):
    motivo = models.CharField(max_length=35)

    def __str__(self):
        return "%s" % (self.motivo)

    class Meta:
        managed = False
        db_table = 'permiso'


class Persona(models.Model):
    nombres = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)
    celular = models.CharField(max_length=15, blank=True, null=True)
    rfid = models.CharField(max_length=10, blank=True, null=True)
    codigo_acceso = models.CharField(max_length=26, blank=True, null=True)

    def __str__(self):
        return "%s %s" % (self.nombres, self.apellidos)

    class Meta:
        managed = False
        db_table = 'persona'


class Planilla(models.Model):
    fecha = models.DateField(default=datetime.now)
    min_tolerancia = models.IntegerField(default=15)
    ubicacion = models.CharField(max_length=35)
    descripcion = models.CharField(max_length=50, verbose_name='Actividad', )
    hora_ingreso = models.TimeField(default=datetime.now)
    hora_salida = models.TimeField(default=datetime.now)
    grupo = models.ForeignKey(Grupo, models.DO_NOTHING)

    def __str__(self):
        return "%s | %s" % (self.fecha, self.descripcion)

    class Meta:
        managed = False
        db_table = 'planilla'


ESTADOS = [('P', 'Presente'), ('A', 'Atrasado'), ('F', 'Falta'), ('L', 'Licencia')]


class PlanillaDetalle(models.Model):
    hora_ingreso = models.TimeField(blank=True, null=True)
    hora_salida = models.TimeField(blank=True, null=True)
    estado = models.CharField(max_length=1, choices=ESTADOS)
    persona = models.ForeignKey(Persona, models.DO_NOTHING)
    planilla = models.ForeignKey(Planilla, on_delete=models.CASCADE, )
    permiso = models.ForeignKey(Permiso, models.DO_NOTHING, blank=True, null=True)
    update_at = models.DateTimeField(blank=True, null=True, default=datetime.now, )

    def __str__(self):
        return "%s" % (self.planilla)

    class Meta:
        managed = False
        db_table = 'planilla_detalle'
        unique_together = (('planilla', 'persona'),)
