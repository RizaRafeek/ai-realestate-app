from rest_framework.permissions import BasePermission, SAFE_METHODS

class UserPermissions(BasePermission):
    def has_permission(self, request, view):
            if request.method == 'GET':
                return True
            else:
                 if request.user.is_authenticated:
                      return True
                 else:
                      return False

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        else:
            if request.user.is_authenticated:
                if request.user == obj.agent:
                    return True
                else:
                    return False
            else:
                return False


class PropertyImagePermissions(BasePermission):
    def has_permission(self, request, view):
        if request.method == 'GET':
            return True
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user == obj.property.agent

    
     
          