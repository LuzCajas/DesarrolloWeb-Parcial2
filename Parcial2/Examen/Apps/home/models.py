from django.db import models

# Create your models here.
class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=100)

    def __str__(self):
        return '%s %s %s' % (self.nombre, self.apellido, self.ciudad)
    
class Video(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    url = models.URLField()

    def __str__(self):
        return '%s %s %s' % (self.titulo, self.descripcion, self.url)