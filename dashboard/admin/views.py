from django.views.generic import TemplateView,UpdateView , ListView ,CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy
from django.db import transaction
from django.contrib import messages
from django.shortcuts import redirect , get_object_or_404
from django.db.models import Q

from dashboard.permissions import HasAdminAccessPermission
from .forms import (AdminSecurityEditForm ,AdminProfileEditForm1 ,AdminProfileEditForm2 , AdminDetailUserForm ,
                    AdminInterviewFeedbackForm , AdminTeachingReportForm)
from accounts.models import UserModel,ProfileModel
from forms.models import InterviewFeedbackModel , VolunteerEducation , TeachingReportModel

class Home(LoginRequiredMixin,HasAdminAccessPermission,TemplateView):
    template_name = 'dashboard/admin/home.html'


class AdminSecurityEditView(
    LoginRequiredMixin,
    HasAdminAccessPermission,
    SuccessMessageMixin,
    PasswordChangeView):

    form_class = AdminSecurityEditForm
    template_name = 'dashboard/admin/security_edit.html'
    success_message = 'رمز عبور با موفقیت تغییر یافت.'
    success_url = reverse_lazy('dashboard:home')


class AdminProfileEditView(LoginRequiredMixin,HasAdminAccessPermission,UpdateView):
    model = UserModel
    form_class = AdminProfileEditForm1
    form_class2 = AdminProfileEditForm2
    template_name = 'dashboard/admin/profile_edit.html'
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


class AdminUserListView(LoginRequiredMixin,HasAdminAccessPermission,ListView):
    model = UserModel
    template_name = 'dashboard/admin/user_list.html'
    paginate_by = 15

    def get_queryset(self, *args, **kwargs):
        queryset=super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(last_name__icontains=search) |
                Q(phone_number__icontains=search)
            )
        return queryset


class AdminDetailUserView(LoginRequiredMixin,HasAdminAccessPermission,SuccessMessageMixin,UpdateView):
    model = UserModel
    form_class = AdminDetailUserForm
    success_message = 'تغییرات با موفقیت ثبت شد.'
    success_url = reverse_lazy('dashboard:admin:user-list')
    template_name = 'dashboard/admin/user_detail.html'

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['ProfileModel']=ProfileModel.objects.get(user=self.object)
        return context


class AdminInterviewFeedbackView(LoginRequiredMixin,HasAdminAccessPermission,SuccessMessageMixin,UpdateView):
    model=InterviewFeedbackModel
    form_class = AdminInterviewFeedbackForm
    template_name = 'dashboard/admin/interview_feedback.html'
    success_message = 'بازخورد شما با موفقیت ثبت شد.'
    success_url = reverse_lazy('dashboard:admin:user-list')

    def get_object(self, queryset=None):
        self.volunteer = get_object_or_404(UserModel , pk=self.kwargs['pk'])
        feedback = InterviewFeedbackModel.objects.filter(
            user=self.volunteer
        ).first()
        if feedback:
            return feedback
        return InterviewFeedbackModel(user=self.volunteer, leader=self.request.user)

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['userform'] = VolunteerEducation.objects.filter(user=self.volunteer).first()
        context['leader']=self.request.user
        context['volunteer'] = self.volunteer
        return context

    def form_valid(self, form):
        form.instance.user=self.volunteer

        if not form.instance.pk:
            form.instance.leader=self.request.user

        return super().form_valid(form)


class AdminTeachingReportView(LoginRequiredMixin,HasAdminAccessPermission,SuccessMessageMixin,CreateView):
    model=TeachingReportModel
    form_class=AdminTeachingReportForm
    template_name = 'dashboard/admin/teaching_report.html'
    success_message = 'گزارش شما با موفقیت ثبت شد.'
    success_url = reverse_lazy('dashboard:admin:user-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['volunteer'] = UserModel.objects.get(pk=self.kwargs['pk'])
        return context

    def form_valid(self, form):
        form.instance.user = get_object_or_404(
            UserModel,
            pk=self.kwargs['pk']
        )

        form.instance.leader = self.request.user

        return super().form_valid(form)


class AdminTeachingReportListView(LoginRequiredMixin,HasAdminAccessPermission,ListView):
    model=TeachingReportModel
    template_name = 'dashboard/admin/teaching_report_list.html'
    paginate_by = 15

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['volunteer'] = UserModel.objects.get(pk=self.kwargs['pk'])
        return context

class AdminInterviewFeedbackDetailView(LoginRequiredMixin,HasAdminAccessPermission,ListView):
    model=InterviewFeedbackModel
    template_name = 'dashboard/admin/interview_feedback_detail.html'

    def get_queryset(self):
        return InterviewFeedbackModel.objects.filter(
            user_id=self.kwargs['pk']
        )
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['volunteer'] = UserModel.objects.get(pk=self.kwargs['pk'])
        return context