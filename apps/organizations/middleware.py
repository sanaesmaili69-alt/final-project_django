class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.tenant = None

        if request.user.is_authenticated:
            membership = (
                request.user.organization_memberships
                .select_related('organization')
                .first()
            )

            if membership:
                request.tenant = membership.organization

        return self.get_response(request)