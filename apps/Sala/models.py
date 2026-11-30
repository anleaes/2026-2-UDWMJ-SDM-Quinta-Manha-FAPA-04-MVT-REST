from django.db import models
from especialidade.models import Especialidade
from profissional_saude.models import Profissional_saude

# Create your models here.

class Sala(models.Model):
    numero = models.CharField('numero', max_length=2)
    status = models.CharField('status',max_length=15)
    setor = models.CharField('setor',max_length=1)
    profissional_saude = models.ForeignKey(Profissional_saude,on_delete=models.CASCADE)
   
    class Meta:
        verbose_name = 'sala'
        verbose_name_plural = 'salas'
        ordering = ['id']

    def __str__(self):
        return f'Sala {self.numero}|Setor {self.setor}'
