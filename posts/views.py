from rest_framework import generics, permissions
from .models import Post
from .serializers import PostSerializer
from .permissions import IsOwnerOrAdminPermission

class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.select_related("owner").all().order_by("-created_at")
    serializer_class = PostSerializer
    def get_permissions(self):
        if self.request.method == "POST":
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class PostRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.select_related("owner").all()
    serializer_class = PostSerializer
    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.AllowAny()]
        return [IsOwnerOrAdminPermission(), permissions.IsAuthenticated()]
