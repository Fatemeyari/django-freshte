from django.urls import path

from accounts import views

app_name='accounts'

urlpatterns = [
    path('signup/' , views.SignUpView.as_view() , name='signup'),
    path('verify-signup/<str:phone_number>/', views.VerifySignUpOTPView.as_view(), name='verify-signup'),

]