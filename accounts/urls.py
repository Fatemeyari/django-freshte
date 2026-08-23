from django.urls import path

from accounts import views

app_name='accounts'

urlpatterns = [
    path('signup/' , views.SignUpView.as_view() , name='signup'),
    path('verify-signup/', views.VerifySignUpOTPView.as_view(), name='verify-signup'),
    path('resend-otp/' , views.ResendVerifySignUpOTPView.as_view() ,name='resend-otp'),
    path('login/' , views.UserLoginView.as_view() , name='login'),
    path('forgot-password/', views.ForgotPasswordView.as_view() , name='forgot-password'),
    path('forgot-password/send-otp/',views.SendForgotOTPView.as_view() , name='send-forgot-password-otp'),
    path("forgot-password/resend-otp/",views.ResendForgotPasswordOTPView.as_view(),name="resend-forgot-password-otp"),
    path("change-password/" , views.ChangePasswordView.as_view() , name='change-password'),
    path('logout/', views.UserLogoutView.as_view(), name='logout'),
    path('home/', views.Home.as_view(), name='home'),

]