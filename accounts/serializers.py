from rest_framework.serializers import ModelSerializer
from rest_framework import serializers

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    phone = serializers.IntegerField()
    password = serializers.IntegerField()
    password2 = serializers.IntegerField()
    