from django import forms
from .models import tarefa

class TarefaForm(forms.ModelForm):
    class Meta:
        model = tarefa
        fields =['nome','descricao','completo']