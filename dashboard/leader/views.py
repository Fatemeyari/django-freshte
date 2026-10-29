from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy


from dashboard.permissions import HasLeaderAccessPermission
from .forms import LeaderSecurityEditForm

class Home(LoginRequiredMixin,HasLeaderAccessPermission,TemplateView):
    template_name = 'dashboard/leader/home.html'


class LeaderSecurityEditView(
    LoginRequiredMixin,
    HasLeaderAccessPermission,
    SuccessMessageMixin,
    PasswordChangeView):

    form_class = LeaderSecurityEditForm
    template_name = 'dashboard/leader/security_edit.html'
    success_message = 'رمز عبور با موفقیت تغییر یافت.'
    success_url = reverse_lazy('dashboard:home')
