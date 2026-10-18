from django.urls import path

from dashboard.normal_user import views
from dashboard.normal_user.views import Home

app_name = 'normal'

urlpatterns = [
    path('home/', Home.as_view(), name='home'),

]