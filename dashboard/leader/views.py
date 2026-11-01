from django.views.generic import TemplateView , UpdateView , ListView , DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy
from django.db import transaction
from django.contrib import messages
from django.shortcuts import redirect
from django.db.models import Q

from dashboard.permissions import HasLeaderAccessPermission
from .forms import LeaderSecurityEditForm , LeaderProfileEditForm1 , LeaderProfileEditForm2
from accounts.models import UserModel,ProfileModel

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

class LeaderProfileEditView(LoginRequiredMixin,HasLeaderAccessPermission,UpdateView):
    model = UserModel
    form_class = LeaderProfileEditForm1
    form_class2 = LeaderProfileEditForm2
    template_name = 'dashboard/leader/profile_edit.html'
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


class LeaderUserListView(LoginRequiredMixin,HasLeaderAccessPermission,ListView):
    model = UserModel
    template_name = 'dashboard/leader/user_list.html'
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

class LeaderDetailUserView(LoginRequiredMixin,HasLeaderAccessPermission,DetailView):
    model = UserModel
    template_name = 'dashboard/leader/user_detail.html'

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['ProfileModel']=ProfileModel.objects.get(user=self.object)
        return context