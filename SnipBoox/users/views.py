from django.shortcuts import render
from django.contrib.auth import authenticate

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from .import serializers


class LoginUser(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self,request):

        print(request.data)
        serializer = serializers.LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data.get('username')
        password = serializer.validated_data.get('password')

        user = authenticate(request, username=username, password=password)
        if(user is None):
            return Response(data={"detail":"No active account found with the given credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        
        def get_token(user):
            return RefreshToken.for_user(user) 
        data={}
        refresh = get_token(user)
        
        data['refresh'] = str(refresh)
        data['access'] = str(refresh.access_token)
           
        
        return Response(data=data)