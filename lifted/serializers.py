from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import Campaign , Pledge


class UserProfileSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = ['id','username','email']
        read_only_fields = ['id','email']
        #thiks reaad ony fiends prevceint t3h4e clintre dform chaing them e
        
class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        #this is the setting section of the class 
        model = User
        fields = ['username','email','password']
        
        
    #we use validated_data like a map that contains the data of current
    def create(self,validated_data):
        user = User(
            username = validated_data['username'],
            email=validated_data['email']
        )
        user.set_password(validated_data['password'])
        #this will has it 
        user.save()
        return user
    

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    
    @classmethod
    def get_token(cls,user):
        token = super().get_token(user)
        token['username']=user.username
        
        return token
    def validate(self,attrs):
        data=super().validate(attrs)
        data.update({
            'user': {
                'id' : self.user.id,
                'username':self.user.username,
                'email':self.user.email,
            }
        })
        return data
    
    

class CampaignSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campaign
        
        fields = [
            'id','creator','title','description','goal','pledged_amount','end_date','status'
        ]
        read_only_fields = ['creator']
        
        

class PledgeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pledge
        
        fields = ['id','campaign','amount','status','backer','create_at']
        
        read_only_fields = ['backer']
        

