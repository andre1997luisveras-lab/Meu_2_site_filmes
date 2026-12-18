from django.db import models


# Tabela de gêneros/categorias (ex.: Ação, Comédia, Romance, Ficção Científica)
class Genero(models.Model):
  nome = models.CharField(max_length=50, unique=True)

  class Meta:
    ordering = ["nome"]

  def __str__(self):
    return self.nome


# Tabela de diretores (ex.: Phil Lord, Christopher Miller)
class Diretor(models.Model):
  nome = models.CharField(max_length=100, unique=True)

  class Meta:
    ordering = ["nome"]
    verbose_name_plural = "Diretores"

  def __str__(self):
    return self.nome


# Tabela principal de filmes
class Filme(models.Model):
  titulo = models.CharField(max_length=100)

  # Permite associar diretores (validaremos no form para aceitar no máximo 2)
  diretores = models.ManyToManyField(
      Diretor, related_name="filmes", blank=True
  )

  ano = models.IntegerField()
  generos = models.ManyToManyField(Genero, related_name="filmes", blank=True)
  nota = models.FloatField()
  capa = models.ImageField(upload_to="capas/", blank=True, null=True)
  visto = models.BooleanField(default=False)

  def __str__(self):
    return f"{self.titulo} ({self.ano})"