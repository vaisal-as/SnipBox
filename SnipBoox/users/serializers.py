from rest_framework import serializers


class LoginSerializer(serializers.Serializer):

    username =serializers.CharField(min_length=2, max_length=60, required=True)
    password = serializers.CharField(min_length=1, max_length=50, required=True)
    
