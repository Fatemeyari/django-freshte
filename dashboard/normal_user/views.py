from django.views.generic import TemplateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db import transaction
from django.shortcuts import redirect

from dashboard.permissions import HasNormalUserAccessPermission
from .forms import NormalUserSecurityEditForm, UserProfileEditForm1, UserProfileEditForm2
from accounts.models import UserModel,ProfileModel
from forms.models import InterviewFeedbackModel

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

class UserProfileEditView(LoginRequiredMixin,HasNormalUserAccessPermission,UpdateView):
    model = UserModel
    form_class = UserProfileEditForm1
    form_class2 = UserProfileEditForm2
    template_name = 'dashboard/normal_user/profile_edit.html'
    success_url = reverse_lazy('dashboard:home')

    def get_object(self, queryset=None):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile, created = ProfileModel.objects.get_or_create(
            user=self.request.user
        )
        if 'form2' in kwargs:
            context['form2'] = kwargs['form2']

        elif self.request.method == 'POST':
            context['form2'] = self.form_class2(
                self.request.POST,
                instance=profile
            )
        else:
            context['form2'] = self.form_class2(
                instance=profile
            )
        return context
    def post(self, request, *args, **kwargs):
        self.object=self.get_object()
        form = self.get_form()
        profile, created = ProfileModel.objects.get_or_create(
            user=self.request.user
        )
        form2=self.form_class2(
            request.POST,
            instance=profile
        )
        if form.is_valid() and form2.is_valid():
            with transaction.atomic():
                form.save()
                form2.save()

            messages.success(request, 'اطلاعات با موفقیت تغییر یافت.')
            return redirect(self.get_success_url())
        context = self.get_context_data(form=form, form2=form2)
        return self.render_to_response(context)

class UserInterviewResultView(LoginRequiredMixin,HasNormalUserAccessPermission,TemplateView):
    template_name = 'dashboard/normal_user/interview_result.html'

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['feedback'] =InterviewFeedbackModel.objects.filter(user=self.request.user).first()
        return context
