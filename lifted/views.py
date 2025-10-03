from django.shortcuts import render


#this isthe file were we define how to handle API requestes


# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import SignupSerializer 
from .serializers import CustomTokenObtainPairSerializer ,UserProfileSerializer
from rest_framework.permissions import IsAuthenticated



class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
    
    
class Signupview(APIView):
    def post(self,request):
        serializer = SignupSerializer(data=request.data)
        
        #we have given the data request 
        
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"user created succesfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(APIView):
    permission_classes=[IsAuthenticated]
    
    def get(self,request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data)
    
    def put(self,requst):
        serializer = UserProfileSerializer(requst.user,data=requst.data,partial =True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=100)
        
        