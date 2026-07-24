from django.urls import path

from accounts import views

app_name='accounts'

urlpatterns = [
    path('signup/' , views.SignUpView.as_view() , name='signup'),
    path('verify-signup/', views.VerifySignUpOTPView.as_view(), name='verify-signup'),
    path('login/' , views.UserLoginView.as_view() , name='login'),
    path('logout/', views.UserLogoutView.as_view() , name='logout')

]