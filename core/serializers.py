from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ("id","email","first_name","last_name","password")
    def create(self, validated):
        return User.objects.create_user(
            email=validated["email"],
            password=validated["password"],
            first_name=validated.get("first_name",""),
            last_name=validated.get("last_name","")
        )

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id","email","first_name","last_name","role")

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField()
    new_password = serializers.CharField()

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        user = self.user
        data["user"] = {"id": user.id, "email": user.email, "role": user.role}
        return data
