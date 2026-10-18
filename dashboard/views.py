from django.shortcuts import render , redirect
from django.views.generic import View
from django.contrib.auth.mixins import LoginRequiredMixin

from accounts.models import UserType
class DashboardHomeView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            if request.user.type == UserType.admin.value:
                return redirect('dashboard:admin:home')
            if request.user.type == UserType.leader.value:
                return redirect('dashboard:leader:home')
            if request.user.type == UserType.normal.value:
                return redirect('dashboard:normal:home')
        else:
            return redirect('accounts:login')
        return super().dispatch(request, *args, **kwargs)

