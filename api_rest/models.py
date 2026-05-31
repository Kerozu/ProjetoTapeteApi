from django.db import models

# Create your models here.
class precos(models.Model):
    data_consulta = models.CharField(max_length=100, default='')
    precos = models.JSONField(default=dict)
    def __str__(self):
        return f'Data: {self.data_consulta} | Preços: {self.precos}'

