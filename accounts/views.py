from django.shortcuts import render
from rest_framework.decorators import APIView
from rest_framework import status
from rest_framework.views import Response
from .serializers import *
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from .models import *

# Create your views here.



class register(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        password2 = request.data.get("password2")
        phone = request.data.get("phone")
        if not username or not password or not password2:
            return Response({"message":"all enters are wrong"}, status=status.HTTP_400_BAD_REQUEST)
        if password != password2:
            return Response({"message":"the passwords are not match"}, status=status.HTTP_400_BAD_REQUEST)
        user = CustomUser.objects.filter(username=username).exists()
        phones = CustomUser.objects.filter(phone=phone).exists()
        if user:
            return Response({"messafe":"this user already was taken"}, status=status.HTTP_400_BAD_REQUEST)
        if phones:
            return Response({"messafe":"this number already was taken"}, status=status.HTTP_400_BAD_REQUEST)
        create_user = CustomUser.objects.create_user(username=username, password=password, phone=phone)
        if create_user:
            return Response({"message":"user created successfully"}, status=status.HTTP_200_OK)
        return Response({"message":"user is not created"}, status=status.HTTP_400_BAD_REQUEST)





class LOginApiview(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        if not username or not password:
            return Response({"error", "all enters are wrong"}, status=status.HTTP_400_BAD_REQUEST)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user=user)
            return Response({"access":str(refresh.access_token), "refresh":str(refresh)}, status=status.HTTP_200_OK)
        return Response({"error":"invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)




class RefreshTokenApiView(APIView):
    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        except Exception as error:
            return Response({"error":str(error)}, status=status.HTTP_400_BAD_REQUEST)



class LOgoutApiview(APIView):
    def post(self, request):
        token = request.data.get("refresh")
        if not token:
            return Response({"error":"Please set refresh token"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            refresh = RefreshToken(token)
            if refresh.payload["user_id"] != request.user.id:
                return Response({"error":"Invalid token"}, status=status.HTTP_400_BAD_REQUEST)
            return Response({"message":"test"}, status=status.HTTP_200_OK)
        except Exception as error:
            return Response({"error":str(error)}, status=status.HTTP_400_BAD_REQUEST)
