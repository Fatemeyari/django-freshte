from django.urls import path

from . import views
app_name = 'normal'

urlpatterns = [
    path('home/', views.Home.as_view(), name='home'),
    path('security-edit/' , views.NormalUserSecurityEditView.as_view() , name='security-edit'),
    path('profile-edit/' , views.UserProfileEditView.as_view() , name='profile-edit'),
    path('interview-result/' , views.UserInterviewResultView.as_view() , name='interview-result'),

]