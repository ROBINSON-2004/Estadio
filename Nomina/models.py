from django.db import models

# Create your models here.

#definicion del modelos equipo 

class Equipo (models.Model):  #modelo que hereda todo ddl framework django 
    id = models.AutoField(primary_key=True) #campo id autoincrementable y llave primaria
    nombre = models.CharField(max_length=50)
    alias = models.CharField(max_length=50)
    fundacion = models.PositiveIntegerField()
    numero_titulos = models.PositiveIntegerField()

    estadio = models.ForeignKey('Estadio', on_delete=models.CASCADE, null=True, blank=True ) 

#Metodo ptoStrin para mostrar el nombre del equipo en el panel de administracion
    def __str__(self):
        return f"{self.nombre} - {self.alias} - {self.fundacion} - Numero de titulos: ({self.numero_titulos} -- Estadio: {self.estadio})"



class Estadio(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=50)
    capacidad = models.PositiveIntegerField()
    

    def __str__(self):
        return f"Nombre del estadio:    {self.nombre}  ---  Ubicación:  ({self.ubicacion}) -- Capacidad: ({self.capacidad})"