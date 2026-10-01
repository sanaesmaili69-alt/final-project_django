
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .permissions import (
    is_team_admin,
    is_team_owner,
    can_edit_team,
)

from .models import Team, TeamMember
from .permissions import (
    is_team_admin,
    is_team_owner,
)


@login_required
def team_list(request):
    teams = Team.objects.filter(
        organization=request.tenant,
        team_members__user=request.user
    ).distinct()

    return render(request, 'teams/team_list.html', {
        'teams': teams,
    })


@login_required
def team_detail(request, team_id):
    team = get_object_or_404(Team,
                             id=team_id,
                             organization=request.tenant)

    if not team.team_members.filter(user=request.user).exists():
        return render(request, '403.html', status=403)

    members = TeamMember.objects.filter(team=team).select_related('user')

    return render(request, 'teams/team_detail.html', {
        'team': team,
        'members': members,
    })


@login_required
def team_delete(request, team_id):
    team = get_object_or_404(Team, id=team_id)

    if not is_team_owner(request.user, team):
        return render(request, '403.html', status=403)

    if request.method == 'POST':
        team.delete()
        return redirect('team_list')

    return render(request, 'teams/team_confirm_delete.html', {
        'team': team,
    })
    
@login_required
def team_edit(request, team_id):
    team = get_object_or_404(Team, id=team_id)

    if not can_edit_team(request.user, team):
        return render(request, '403.html', status=403)

    if request.method == 'POST':
        team.name = request.POST.get('name')
        team.save()

        return redirect('team_detail', team_id=team.id)

    return render(request, 'teams/team_edit.html', {
        'team': team,
    })
    
@login_required
def team_detail(request, team_id):
    team = get_object_or_404(Team, id=team_id)

    if team.organization != request.tenant:
        return render(request, '403.html', status=403)

    if not team.team_members.filter(user=request.user).exists():
        return render(request, '403.html', status=403)

    members = TeamMember.objects.filter(team=team).select_related('user')

    return render(request, 'teams/team_detail.html', {
        'team': team,
        'members': members,
    })