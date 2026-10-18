from django.views.generic import TemplateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy

from dashboard.permissions import HasNormalUserAccessPermission
from .forms import NormalUserSecurityEditForm

class Home(LoginRequiredMixin,HasNormalUserAccessPermission,TemplateView):
    template_name = 'dashboard/normal_user/home.html'

class NormalUserSecurityEditView(
    LoginRequiredMixin,
    HasNormalUserAccessPermission,
    SuccessMessageMixin,
    PasswordChangeView,):

    form_class = NormalUserSecurityEditForm
    template_name = 'dashboard/normal_user/security_edit.html'
    success_message = 'رمز عبور با موفقیت تغییر یافت.'
    success_url = reverse_lazy('dashboard:home')

