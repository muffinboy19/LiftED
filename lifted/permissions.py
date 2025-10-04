from rest_framework import permissions

class IsOnwerOrReadOnly(permissions.BasePermission):
    # this is the allow only t he own3er of the object to edittt it 
    
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.creator==request.user