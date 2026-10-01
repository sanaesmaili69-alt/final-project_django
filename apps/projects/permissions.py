from apps.teams.permissions import get_team_membership


def can_view_project(user, project):
    membership = get_team_membership(user, project.team)
    return membership is not None


def can_create_project(user, team):
    membership = get_team_membership(user, team)

    if not membership:
        return False

    return membership.role in ['owner', 'admin']


def can_edit_project(user, project):
    membership = get_team_membership(user, project.team)

    if not membership:
        return False

    return membership.role in ['owner', 'admin']


def can_delete_project(user, project):
    membership = get_team_membership(user, project.team)

    if not membership:
        return False

    return membership.role == 'owner'