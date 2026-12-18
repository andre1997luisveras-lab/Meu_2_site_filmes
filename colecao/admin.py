from django.contrib import admin
from .models import Diretor, Filme, Genero


@admin.register(Diretor)
class DiretorAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    search_fields = ("nome",)


@admin.register(Genero)
class GeneroAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    search_fields = ("nome",)


@admin.register(Filme)
class FilmeAdmin(admin.ModelAdmin):
    list_display = ("titulo", "mostrar_diretores", "ano", "nota", "visto")
    list_filter = ("ano", "diretores", "generos", "visto")
    search_fields = ("titulo", "diretores__nome")
    filter_horizontal = ("diretores", "generos")

    def mostrar_diretores(self, obj):
        return ", ".join(d.nome for d in obj.diretores.all())

    mostrar_diretores.short_description = "Diretores"