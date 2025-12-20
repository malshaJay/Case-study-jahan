from rest_framework import serializers
from .models import UserPreference, User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"

class UserPreferenceSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = UserPreference
        fields = ["id", "user", "email_notifications", "theme_color"]

class UserPreferenceDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPreference
        fields = "__all__"
        read_only_fields  = ("id", "user")
