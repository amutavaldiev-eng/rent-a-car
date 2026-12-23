from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework.views import APIView
from accaunt.serializer import *
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from django.contrib.auth.decorators import login_required
from rest_framework_simplejwt.tokens import RefreshToken



class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
    



class LoginAPIview(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        if not username or not password:
            return Response({"error": "Fill all fields"})
        user = authenticate(request, username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user=user)
            return Response({
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            },status=status.HTTP_200_OK)

        return Response({"error": "Invalid credentials"},status=status.HTTP_400_BAD_REQUEST)
    
            
    
class RefreshTokenAPIView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
            return Response(serializer.validated_data,status=status.HTTP_200_OK)
        except Exception as error:
            return Response({"error":str(error)},status=status.HTTP_400_BAD_REQUEST)
        
        
class LogoutApi(APIView):
    def post(self,request):
        tokens = request.data.get('refresh')
        if not tokens:
            return Response({'error':"Inavalid refresh token"},status=status.HTTP_400_BAD_REQUEST)
        try:
            refresh = RefreshToken(tokens)
            if refresh.payload['user_id'] != request.user.id:
                return Response({'error':'Invalid tokins'},status=status.HTTP_400_BAD_REQUEST)
            refresh.blacklist()
            return Response({"message":"logout"},status=status.HTTP_200_OK)
        except Exception as error:
            return Response({'error':str(error)},status=status.HTTP_400_BAD_REQUEST)

