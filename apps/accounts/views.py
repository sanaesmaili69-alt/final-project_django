from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.db.models import Count, Q
from django.shortcuts import render, redirect

from apps.teams.models import Team
from apps.projects.models import Project
from apps.tasks.models import Task


def home(request):
    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


@login_required
def dashboard(request):

    tenant = request.tenant

    teams = Team.objects.filter(
        organization=tenant,
        team_members__user=request.user
    ).distinct()

    projects = Project.objects.filter(
        organization=tenant,
        team__team_members__user=request.user
    ).distinct()

    tasks = Task.objects.filter(
        organization=tenant,
        team__team_members__user=request.user
    ).distinct()

    task_stats = tasks.aggregate(
        total=Count('id'),

        todo=Count(
            'id',
            filter=Q(status='todo')
        ),

        in_progress=Count(
            'id',
            filter=Q(status='in_progress')
        ),

        review=Count(
            'id',
            filter=Q(status='review')
        ),

        done=Count(
            'id',
            filter=Q(status='done')
        ),
    )

    latest_tasks = tasks.select_related(
        'project',
        'team',
        'assigned_to'
    ).order_by(
        '-created_at'
    )[:5]

    context = {
        'team_count': teams.count(),
        'project_count': projects.count(),
        'task_stats': task_stats,
        'latest_tasks': latest_tasks,
    }

    return render(
        request,
        'dashboard.html',
        context
    )


def logout_view(request):
    logout(request)
    return redirect('home')