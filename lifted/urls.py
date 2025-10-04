from django.urls import path,include
from .views import Signupview , CustomTokenObtainPairView,UserProfileView,CampaignViewSet,PledgeViewSet
from rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'campaigns',CampaignViewSet,basename='campaign')
router.register(r'pledges',PledgeViewSet,basename='pledge')
urlpatterns = [
    path('',include(router.urls)),
    path('signup/',Signupview.as_view(),name='signup'), 
    path('login/',CustomTokenObtainPairView.as_view(),name='token_obtain_pair'),
    path('refresh/',TokenRefreshView.as_view(),name='token_refresh'),
    path('profile/',UserProfileView.as_view(),name='profile'),
]
