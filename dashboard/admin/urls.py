from django.urls import path

from . import views
app_name = 'admin'

urlpatterns = [
    path('home/', views.Home.as_view(), name='home'),
    path('security-edit/', views.AdminSecurityEditView.as_view(), name='security-edit'),

]