from django.db import models

# Create your models here.
class Genero(models.Model):
    nome = models.CharField(max_length=50)

    def __str__(self):
        return self.nome

class Filme(models.Model):
    titulo = models.CharField(max_length=100)
    diretor = models.CharField(max_length=100)
    ano = models.IntegerField()
    genero = models.ForeignKey(Genero, on_delete=models.SET_NULL,
    null=True, blank=True)
    nota = models.FloatField()
    capa = models.ImageField(upload_to="capas/", blank=True, null=True)
    visto = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo

capa = models.ImageField(upload_to="capas/", blank=True, null=True)
