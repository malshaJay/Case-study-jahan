from rest_framework import serializers
from users.models import BaseUser


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = BaseUser
        fields = ["id", "first_name", "last_name", "email", "username"]
        read_only_fields = ("id", "username")