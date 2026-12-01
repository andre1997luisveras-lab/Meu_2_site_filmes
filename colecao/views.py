from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import Genero, Filme
from .forms import FilmeForm


def inicio(request):
    return render(request, "inicio.html")

def filme(request):
    dados = {"filme": Filme.objects.all()}
    return render(request, "filme.html", dados)

def novo_filme(request):
    if request.method == "POST":
        form = FilmeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("/filme/")

    else:
        form = FilmeForm
    return render(request, "form_filme.html", {"form": form, "titulo": "Novo filme"})

def detalhe_filme(request, id):
    item = get_object_or_404(Filme, id=id)
    return render(request, "detalhe_filme.html", {"item": item})

def editar_filme(request, id):
    item = get_object_or_404(Filme, id=id)
    if request.method == "POST":
        form = FilmeForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect("/filme/")
    else:
        form = FilmeForm(instance=item)
    return render(request, "form_filme.html", {"form": form, "titulo": "Editar filme"})

def excluir_filme(request, id):
    item = get_object_or_404(Filme, id=id)
    if request.method == "POST":
        item.delete()
        return redirect("/filme/")
    return render(request, "excluir_filme.html", {"item": item})