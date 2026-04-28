from django.db import models

class Sensor(models.Model):
    nombre = models.CharField(max_length=50)
    data = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre