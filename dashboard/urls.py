from django.urls import path , include

from dashboard import views

app_name = 'dashboard'


urlpatterns = [
    path('home/' , views.DashboardHomeView.as_view(), name='home'),
    path('admin/' , include("dashboard.admin.urls")),
    path('leader/', include("dashboard.leader.urls")),
    path('user/', include("dashboard.normal_user.urls")),


]