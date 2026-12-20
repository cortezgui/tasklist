from django.db import models


class Task(models.Model):
    """Representa uma tarefa da lista (mantém a lógica do taskflow.py original)."""
    nome = models.CharField(max_length=200, verbose_name="tarefa")
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name="criado em")

    class Meta:
        ordering = ['-criado_em']
        verbose_name = "tarefa"
        verbose_name_plural = "tarefas"

    def __str__(self):
        return self.nome
