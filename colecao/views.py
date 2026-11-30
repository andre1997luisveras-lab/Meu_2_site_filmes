from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import Genero, Filme
from .forms import FilmeForm

def filme(request):
    dados = {"livros": Filme.objects.all()}
    return render(request, "filme.html", dados)

def novo_filme(request):
    if request.method == "POST":
        form = FilmeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/filme/")

    else:
        form = FilmeForm
    return render(request, "form_livro.html", {"form": form, "titulo": "Novo filme"})

def detalhe_filme(request, id):
    item = get_object_or_404(Filme, id=id)
    return render(request, "detalhe_filme.html", {"item": item})
