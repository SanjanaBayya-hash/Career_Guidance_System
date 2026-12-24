from rest_framework.authentication import SessionAuthentication

class CsrfSessionAuthentication(SessionAuthentication):
    """Require CSRF on every unsafe browser request, including anonymous auth calls."""
    def authenticate(self, request):
        self.enforce_csrf(request)
        return super().authenticate(request)
