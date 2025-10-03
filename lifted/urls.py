from django.urls import path
from .views import Signupview , CustomTokenObtainPairView,UserProfileView
from rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView

urlpatterns = [
    path('signup/',Signupview.as_view(),name='signup'), 
    path('login/',CustomTokenObtainPairView.as_view(),name='token_obtain_pair'),
    path('refresh/',TokenRefreshView.as_view(),name='token_refresh'),
    path('profile/',UserProfileView.as_view(),name='profile'),
]
