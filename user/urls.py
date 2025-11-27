from django.urls import path

from .views import UserProfileViewSet, UserRegistrationView, PhoneVerificationView, SMSVerifyView

urlpatterns = [
    path('user-profile/', UserProfileViewSet.as_view({'get': 'list'}) ),
    path('user-registration/', UserRegistrationView.as_view() ),
    path('phone-verification/', PhoneVerificationView.as_view() ),
    path('sms-verify/', SMSVerifyView.as_view() ),
]