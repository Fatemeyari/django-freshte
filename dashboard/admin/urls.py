from django.urls import path

from . import views
app_name = 'admin'

urlpatterns = [
    path('home/', views.Home.as_view(), name='home'),
    path('security-edit/', views.AdminSecurityEditView.as_view(), name='security-edit'),
    path('profile-edit/', views.AdminProfileEditView.as_view(), name='profile-edit'),
    path('user-list/', views.AdminUserListView.as_view(), name='user-list'),

]