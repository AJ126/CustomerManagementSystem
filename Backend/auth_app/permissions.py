from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminUserCustom(BasePermission):
    def has_permission(self, request, view):
        return (request.user and request.user.is_authenticated and request.user.is_staff)


class ReadOnlyOrStaffPermission(BasePermission):
    def has_permission(self, request, view):
        # Allow everyone to read
        # safe methods = GET, HEAD or OPTIONS
        if request.method in SAFE_METHODS:
            return True
        # Allow only staff users to write
        return (request.user.is_authenticated and request.user.is_staff)

'''
    we use this has_object_permission() method for below requirement:
        Requirement:
            - Shiv should access his own profile.
            - Parvati should access her own profile.
            - Shiv should not access Parvati's profile.
'''
class IsOwnerPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.created_by == request.user