from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

from dashboard.permissions import HasLeaderAccessPermission

class Home(LoginRequiredMixin,HasLeaderAccessPermission,TemplateView):
    template_name = 'dashboard/leader/home.html'
