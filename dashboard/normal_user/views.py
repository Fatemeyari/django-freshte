from django.views.generic import TemplateView

from dashboard.permissions import HasNormalUserAccessPermission


class Home(HasNormalUserAccessPermission,TemplateView):
    template_name = 'dashboard/normal_user/home.html'