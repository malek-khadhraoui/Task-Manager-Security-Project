from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.paginator import Paginator
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods
from .models import Task
from .forms import TaskForm
from logss.utils import log_security_event

def is_admin(user):
    return user.is_authenticated and user.role == 'admin' and user.statut == 'actif'

@login_required
def dashboard(request):
    tasks = Task.objects.filter(user=request.user).order_by('-date_creation')
    pending_count = tasks.filter(etat=False).count()
    completed_count = tasks.filter(etat=True).count()
    
    paginator = Paginator(tasks, 5)
    page_number = request.GET.get('page')
    tasks_page = paginator.get_page(page_number)
    
    return render(request, 'tasks/dashboard.html', {
        'tasks': tasks_page,
        'pending_count': pending_count,
        'completed_count': completed_count,
    })

@login_required
@csrf_protect
def task_add(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            log_security_event(
                request.user.email,
                'AJOUT_TACHE',
                request.META.get('REMOTE_ADDR'),
                f"Ajout de la tâche: {task.titre}"
            )
            messages.success(request, 'Tâche ajoutée avec succès!')
            return redirect('dashboard')
    else:
        form = TaskForm()
    
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Ajouter une tâche'})

@login_required
def task_edit(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            log_security_event(
                request.user.email,
                'MODIFICATION_TACHE',
                request.META.get('REMOTE_ADDR'),
                f"Modification de la tâche: {task.titre}"
            )
            messages.success(request, 'Tâche modifiée avec succès!')
            return redirect('dashboard')
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Modifier la tâche'})

@login_required
@require_http_methods(["POST"])
def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task_title = task.titre
    log_security_event(
        request.user.email,
        'SUPPRESSION_TACHE',
        request.META.get('REMOTE_ADDR'),
        f"Suppression de la tâche: {task_title}"
    )
    task.delete()
    messages.success(request, 'Tâche supprimée avec succès!')
    return redirect('dashboard')

@login_required
@require_http_methods(["POST"])
def task_toggle(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.etat = not task.etat
    task.save()
    status = "terminée" if task.etat else "reprise"
    log_security_event(
        request.user.email,
        'CHANGEMENT_ETAT_TACHE',
        request.META.get('REMOTE_ADDR'),
        f"Tâche marquée comme {status}: {task.titre}"
    )
    messages.success(request, f'Tâche marquée comme {status}!')
    return redirect('dashboard')

@login_required
@user_passes_test(is_admin)
def admin_tasks(request):
    tasks = Task.objects.all().select_related('user').order_by('-date_creation')
    paginator = Paginator(tasks, 20)
    page_number = request.GET.get('page')
    tasks_page = paginator.get_page(page_number)
    return render(request, 'tasks/admin_tasks.html', {'tasks': tasks_page})