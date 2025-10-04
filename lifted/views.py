from django.shortcuts import render


#this isthe file were we define how to handle API requestes


# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status , viewsets
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import Campaign , Pledge
from .permissions import IsOnwerOrReadOnly 
from .serializers import SignupSerializer , CampaignSerializer , PledgeSerializer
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
    
    
class CampaignViewSet(viewsets.ModelViewSet):
    queryset = Campaign.objects.all()
    serializer_class = CampaignSerializer
    
    permission_classes = [IsAuthenticated ,IsOnwerOrReadOnly]
    
    def perform_create(self,serialzer):
        print(f"USER MAKING REQUEST: {self.request.user}")
        serialzer.save(creator=self.request.user)
        
        
        
class PledgeViewSet(viewsets.ModelViewSet):
    queryset = Pledge.objects.all()
    serializer_class = PledgeSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return self.request.user.pledges.all()
    
    def perform_create(self,serializer):
        serializer.save(backer=self.request.user)
        
    
        
        