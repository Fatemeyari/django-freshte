from django.urls import path

from website import views

app_name='website'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('contact-us/', views.ContactUsView.as_view(), name='contact-us'),
    path('about-us/', views.AboutUsView.as_view(), name='about-us'),


]