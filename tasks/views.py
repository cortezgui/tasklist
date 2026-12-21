from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Task
from .forms import TaskForm


def task_list(request):
    """Exibe a lista atual de tarefas (equivalente ao print(lista) do original)."""
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'total': tasks.count(),
    })


def add_task(request):
    """
    Loop de adicao de tarefas.
    Espelha o bloco 'while True' do taskflow.py: adiciona uma tarefa por vez e
    so para quando o usuario escolhe finalizar.
    """
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            nome = form.cleaned_data['nome']
            Task.objects.create(nome=nome)
            messages.success(request, f'Tarefa "{nome}" adicionada à lista.')

            # 'continuar' == 's' -> continua adicionando; 'n' -> finaliza e vai pra lista
            if request.POST.get('continuar') == 'n':
                return redirect('tasks:task_list')
            return redirect('tasks:add_task')
    else:
        form = TaskForm()

    return render(request, 'tasks/add_task.html', {'form': form})


def remove_task(request):
    """
    Loop de remocao de tarefas.
    Espelha o bloco 'quer remover algo?' do taskflow.py: remove uma tarefa por
    nome (somente a primeira ocorrencia, igual ao lista.remove do original).
    """
    tasks = Task.objects.all()

    if request.method == 'POST':
        nome = request.POST.get('nome', '').strip()
        if nome:
            task = Task.objects.filter(nome=nome).first()
            if task:
                task.delete()
                messages.success(request, f'Tarefa "{nome}" removida da lista.')
            else:
                messages.error(request, f'Essa task nao ta na lista: "{nome}".')

        # se a lista ficou vazia, encerra a remocao
        if not Task.objects.exists():
            messages.warning(request, 'A lista esta vazia.')
            return redirect('tasks:task_list')

        # 'continuar2' == 'n' -> finaliza remocoes; s -> continua removendo
        if request.POST.get('continuar2') == 'n':
            return redirect('tasks:task_list')
        return redirect('tasks:remove_task')

    return render(request, 'tasks/remove_task.html', {'tasks': tasks})


def clear_tasks(request):
    """Limpa toda a lista (opcao extra para recomeçar)."""
    Task.objects.all().delete()
    messages.success(request, 'Lista limpa com sucesso.')
    return redirect('tasks:task_list')
