from rest_framework.throttling import UserRateThrottle

class ProtectedThrottle(UserRateThrottle):
    scope = 'protected_route'

