from django import forms
from django.core.exceptions import ValidationError
from .models import Diretor, Filme


class FilmeForm(forms.ModelForm):
  diretores_texto = forms.CharField(
      label="Diretore(s) (até 4, separados por vírgula)",
      required=False,
      widget=forms.TextInput(
          attrs={"placeholder": "Ex.: Diretor 1, Diretor 2, Diretor 3, Diretor 4"}
      ),
  )

  class Meta:
    model = Filme
    fields = ["titulo", "ano", "generos", "nota", "visto", "capa"]

  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    if self.instance and self.instance.pk:
      nomes = ", ".join(self.instance.diretores.values_list("nome", flat=True))
      self.fields["diretores_texto"].initial = nomes

  def clean_diretores_texto(self):
    texto = self.cleaned_data.get("diretores_texto", "").strip()
    if not texto:
      return []

    nomes = [nome.strip() for nome in texto.split(",") if nome.strip()]
    nomes_unicos = list(dict.fromkeys(nomes))

    if len(nomes_unicos) > 4:
      raise ValidationError("Você pode selecionar no máximo 4 diretores.")

    return nomes_unicos

  def save(self, commit=True):
    filme = super().save(commit=commit)

    def salvar_diretores():
      nomes = self.cleaned_data.get("diretores_texto", [])
      objetos = [Diretor.objects.get_or_create(nome=nome)[0] for nome in nomes]
      filme.diretores.set(objetos)

    if commit:
      salvar_diretores()
    else:
      old_save_m2m = self.save_m2m

      def save_m2m():
        old_save_m2m()
        salvar_diretores()

      self.save_m2m = save_m2m

    return filme