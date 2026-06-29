from rest_framework.permissions import BasePermission


class IsRedirectRuleOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.created_by_id == request.user.id
