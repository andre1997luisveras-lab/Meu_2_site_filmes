from django.shortcuts import render, redirect, get_object_or_404
from .models import Genero, Diretor, Filme
from .forms import FilmeForm


def inicio(request):
    return render(request, "inicio.html")


def filme(request):
    # Busca os filmes e já carrega os gêneros e diretores relacionados
    filmes = Filme.objects.prefetch_related("generos", "diretores").all()

    # Pega o que o usuário escolheu nos filtros (se não escolheu nada, vem vazio "")
    genero_id = request.GET.get("genero", "").strip()
    diretor_id = request.GET.get("diretor", "").strip()
    ano = request.GET.get("ano", "").strip()

    # Aplica os filtros apenas quando algum campo foi selecionado
    if genero_id:
        filmes = filmes.filter(generos__id=genero_id)
    if diretor_id:
        filmes = filmes.filter(diretores__id=diretor_id)
    if ano:
        filmes = filmes.filter(ano=ano)

    # Evita filme repetido caso tenha mais de um gênero ou diretor
    filmes = filmes.distinct()

    # Listas para preencher os <select> de filtro no template
    generos = Genero.objects.all().order_by("nome")
    diretores = Diretor.objects.all().order_by("nome")
    anos = (
        Filme.objects.values_list("ano", flat=True)
        .distinct()
        .order_by("-ano")
    )

    dados = {
        "filme": filmes,
        "generos": generos,
        "diretores": diretores,
        "anos": anos,
        "genero_selecionado": genero_id,
        "diretor_selecionado": diretor_id,
        "ano_selecionado": ano,
    }
    return render(request, "filme.html", dados)


def novo_filme(request):
    if request.method == "POST":
        form = FilmeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("/filme/")
    else:
        form = FilmeForm()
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