from django.urls import path

from . import views
app_name = 'normal'

urlpatterns = [
    path('home/', views.Home.as_view(), name='home'),
    path('security-edit/' , views.NormalUserSecurityEditView.as_view() , name='security-edit'),

]