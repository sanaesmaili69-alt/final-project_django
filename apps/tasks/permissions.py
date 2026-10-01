from apps.teams.models import TeamMember


def get_team_role(user, team):
    membership = TeamMember.objects.filter(
        user=user,
        team=team
    ).first()

    if not membership:
        return None

    return membership.role


def can_view_task(user, task):
    return get_team_role(user, task.team) in [
        'owner',
        'admin',
        'member',
        'viewer',
    ]


def can_create_task(user, team):
    return get_team_role(user, team) in [
        'owner',
        'admin',
        'member',
    ]


def can_edit_task(user, task):
    return get_team_role(user, task.team) in [
        'owner',
        'admin',
        'member',
    ]


def can_delete_task(user, task):
    return get_team_role(user, task.team) in [
        'owner',
        'admin',
    ]