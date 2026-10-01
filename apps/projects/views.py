from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Project
from .permissions import (
    can_view_project,
    can_create_project,
    can_edit_project,
    can_delete_project,
)

from apps.teams.models import Team


@login_required
def project_list(request):
    projects = Project.objects.filter(
        organization=request.tenant,
        team__team_members__user=request.user
    ).select_related(
        'team',
        'created_by'
    ).distinct()

    return render(request, 'projects/project_list.html', {
        'projects': projects,
    })


@login_required
def project_detail(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id
    )

    if project.organization != request.tenant:
        return render(request, '403.html', status=403)

    if not can_view_project(request.user, project):
        return render(request, '403.html', status=403)

    return render(request, 'projects/project_detail.html', {
        'project': project,
    })


@login_required
def project_create(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        description = request.POST.get('description')
        team_id = request.POST.get('team')
        status = request.POST.get('status')

        team = get_object_or_404(
            Team,
            id=team_id,
            organization=request.tenant
        )

        if not can_create_project(request.user, team):
            return render(request, '403.html', status=403)

        Project.objects.create(
            name=name,
            description=description,
            organization=request.tenant,
            team=team,
            created_by=request.user,
            status=status,
        )

        return redirect('project_list')

    teams = Team.objects.filter(
        organization=request.tenant,
        team_members__user=request.user
    ).distinct()

    return render(request, 'projects/project_create.html', {
        'teams': teams,
    })


@login_required
def project_edit(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        organization=request.tenant
    )

    if not can_edit_project(request.user, project):
        return render(request, '403.html', status=403)

    if request.method == 'POST':

        project.name = request.POST.get('name')
        project.description = request.POST.get('description')
        project.status = request.POST.get('status')

        project.save()

        return redirect(
            'project_detail',
            project_id=project.id
        )

    return render(request, 'projects/project_edit.html', {
        'project': project,
    })


@login_required
def project_delete(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        organization=request.tenant
    )

    if not can_delete_project(request.user, project):
        return render(request, '403.html', status=403)

    if request.method == 'POST':

        project.delete()

        return redirect('project_list')

    return render(request, 'projects/project_confirm_delete.html', {
        'project': project,
    })