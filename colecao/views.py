from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import Genero, Filme

def filme(request):
    dados = {"livros": Filme.objects.all()}
    return render(request, "filme.html", dados)
