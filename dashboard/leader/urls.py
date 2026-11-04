from django.urls import path
from . import views

app_name = 'leader'

urlpatterns = [
    path('home/', views.Home.as_view(), name='home'),
    path('security-edit/', views.LeaderSecurityEditView.as_view(), name='security-edit'),
    path('profile-edit/', views.LeaderProfileEditView.as_view(), name='profile-edit'),
    path('user-list/',views.LeaderUserListView.as_view(), name='user-list'),
    path('user-detail/<int:pk>/',views.LeaderDetailUserView.as_view(), name='user-detail'),
    path('interview-feedback/<int:pk>/', views.LeaderInterviewFeedbackView.as_view(), name='interview-feedback'),
    path('teaching-report/<int:pk>/', views.LeaderTeachingReportView.as_view(), name='teaching-report'),


]