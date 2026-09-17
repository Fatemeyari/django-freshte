from django.urls import path

from forms import views

app_name = 'forms'


urlpatterns = [
    path('', views.ListFormView.as_view() , name='forms'),
    path('volunteer-education/', views.VolunteerEducationView.as_view() , name='forms-volunteer-education'),
]