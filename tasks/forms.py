from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['nome']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'digite a task que voce deseja adicionar:',
                'autocomplete': 'off',
            }),
        }
        labels = {
            'nome': 'digite a task que voce deseja adicionar:',
        }
