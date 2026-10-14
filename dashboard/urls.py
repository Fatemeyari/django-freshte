from django.urls import path , include

app_name = 'dashboard'


urlpatterns = [
    path('admin/' , include("dashboard.admin.urls")),
    path('leader/', include("dashboard.leader.urls")),
    path('user/', include("dashboard.normal_user.urls")),


]