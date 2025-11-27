from django.urls import path
from .views import PostListCreateView, PostRetrieveUpdateDestroyView

urlpatterns = [
    path("", PostListCreateView.as_view(), name="posts"),
    path("<int:pk>/", PostRetrieveUpdateDestroyView.as_view(), name="post_detail"),
]
