from rest_framework import serializers
from .models import Post
from django.contrib.auth import get_user_model

User = get_user_model()

class PostSerializer(serializers.ModelSerializer):
    owner = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = ("id","title","content","owner","created_at")
    def get_owner(self, obj):
        return {"id": obj.owner.id, "email": obj.owner.email}
