from django.urls import path

from . import views
app_name = 'admin'

urlpatterns = [
    path('home/', views.Home.as_view(), name='home'),
    path('security-edit/', views.AdminSecurityEditView.as_view(), name='security-edit'),
    path('profile-edit/', views.AdminProfileEditView.as_view(), name='profile-edit'),
    path('user-list/', views.AdminUserListView.as_view(), name='user-list'),
    path('user-detail/<int:pk>/', views.AdminDetailUserView.as_view(), name='user-detail'),
    path('interview-feedback/<int:pk>/', views.AdminInterviewFeedbackView.as_view(), name='interview-feedback'),
    path('teaching-report/<int:pk>/' ,views.AdminTeachingReportView.as_view(), name='teaching-report' ),
    path('teaching-report-list/<int:pk>/', views.AdminTeachingReportListView.as_view(), name='teaching-report-list'),
    path('interview-feedback-result/<int:pk>/', views.AdminInterviewFeedbackResultListView.as_view(), name='interview-feedback-result'),

]