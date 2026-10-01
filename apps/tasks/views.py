
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator

from .models import Task
from .forms import TaskForm
from .permissions import (
    can_create_task,
    can_delete_task,
    can_edit_task,
    can_view_task,
)

from apps.projects.models import Project
from apps.teams.models import Team



@login_required
def task_list(request):

    tasks = Task.objects.filter(
        organization=request.tenant,
        team__team_members__user=request.user
    ).select_related(
        'project',
        'team',
        'assigned_to',
        'created_by'
    ).distinct()

    search = request.GET.get('search', '').strip()
    status = request.GET.get('status', '')
    priority = request.GET.get('priority', '')

    if search:
        tasks = tasks.filter(
            title__icontains=search
        )

    if status:
        tasks = tasks.filter(
            status=status
        )

    if priority:
        tasks = tasks.filter(
            priority=priority
        )

    paginator = Paginator(tasks, 10)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'tasks/task_list.html', {
        'page_obj': page_obj,
        'search': search,
        'selected_status': status,
        'selected_priority': priority,
        'status_choices': Task.STATUS_CHOICES,
        'priority_choices': Task.PRIORITY_CHOICES,
    })
@login_required
def task_detail(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        organization=request.tenant,
        team__team_members__user=request.user
    )

    if not can_view_task(request.user, task):
        return render(request, '403.html', status=403)

    return render(request, 'tasks/task_detail.html', {
        'task': task,
    })


@login_required
def task_create(request):

    teams = Team.objects.filter(
        organization=request.tenant,
        team_members__user=request.user
    ).distinct()

    projects = Project.objects.filter(
        organization=request.tenant,
        team__team_members__user=request.user
    ).distinct()

    users = User.objects.filter(
        organization_memberships__organization=request.tenant,
        team_memberships__team__in=teams
    ).distinct()

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            team_id = request.POST.get('team')
            project_id = request.POST.get('project')
            assigned_to_id = request.POST.get('assigned_to')

            team = get_object_or_404(
                Team,
                id=team_id,
                organization=request.tenant,
                team_members__user=request.user
            )

            if not can_create_task(request.user, team):
                return render(
                    request,
                    '403.html',
                    status=403
                )

            project = get_object_or_404(
                Project,
                id=project_id,
                organization=request.tenant,
                team=team
            )

            assigned_to = None

            if assigned_to_id:

                assigned_to = get_object_or_404(
                    User,
                    id=assigned_to_id,
                    organization_memberships__organization=request.tenant,
                    team_memberships__team=team
                )

            task = form.save(commit=False)

            task.organization = request.tenant
            task.project = project
            task.team = team
            task.assigned_to = assigned_to
            task.created_by = request.user

            task.save()

            return redirect('task_list')

    else:

        form = TaskForm()

    return render(request, 'tasks/task_create.html', {
        'form': form,
        'projects': projects,
        'teams': teams,
        'users': users,
    })


@login_required
def task_edit(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        organization=request.tenant,
        team__team_members__user=request.user
    )

    if not can_edit_task(request.user, task):
        return render(request, '403.html', status=403)

    if request.method == 'POST':

        form = TaskForm(
            request.POST,
            instance=task
        )

        if form.is_valid():

            form.save()

            return redirect(
                'task_detail',
                task_id=task.id
            )

    else:

        form = TaskForm(
            instance=task
        )

    return render(request, 'tasks/task_edit.html', {
        'form': form,
        'task': task,
    })


@login_required
def task_delete(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        organization=request.tenant,
        team__team_members__user=request.user
    )

    if not can_delete_task(request.user, task):
        return render(request, '403.html', status=403)

    if request.method == 'POST':

        task.delete()

        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {
        'task': task,
    })
