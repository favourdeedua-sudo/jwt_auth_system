from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.models import User
from .serializers import RegisterSerializer, UserSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class ProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class DashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        # Example protected data
        data = {
            'message': f'Welcome {request.user.username}! This is a protected dashboard.'
        }
        return Response(data)

from django.shortcuts import render, redirect
from django.views import View
from rest_framework.permissions import AllowAny

# Simple template pages (no auth checks here; JS handles tokens)
class RegisterPageView(View):
    def get(self, request):
        return render(request, "accounts/register.html")

class LoginPageView(View):
    def get(self, request):
        return render(request, "accounts/login.html")

class DashboardPageView(View):
    def get(self, request):
        # The page will fetch protected data using the stored token
        return render(request, "accounts/dashboard.html")
