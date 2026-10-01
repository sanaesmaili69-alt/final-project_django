def get_team_membership(user, team):
    return team.team_members.filter(user=user).first()


def is_team_owner(user, team):
    membership = get_team_membership(user, team)
    return membership and membership.role == 'owner'


def is_team_admin(user, team):
    membership = get_team_membership(user, team)
    return membership and membership.role in ['owner', 'admin']


def is_team_member(user, team):
    membership = get_team_membership(user, team)
    return membership and membership.role in ['owner', 'admin', 'member']


def is_team_viewer(user, team):
    return get_team_membership(user, team) is not None

def can_edit_team(user, team):
    return is_team_admin(user, team)