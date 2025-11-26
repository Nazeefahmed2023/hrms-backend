from rest_framework.permissions import BasePermission

class IsAdminOrHR(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and \
               (request.user.role == 'ADMIN' or request.user.role == 'HR')

class IsManager(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and \
               (request.user.role == 'MANAGER' or request.user.role == 'ADMIN')

class IsSelfOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.role == 'ADMIN' or obj.user == request.user
