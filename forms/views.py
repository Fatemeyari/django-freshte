from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView, View
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin

from .forms import VolunteerEducationForm
from .models import VolunteerEducation


class ListFormView(TemplateView):
    template_name = 'forms/forms.html'


class VolunteerEducationView(LoginRequiredMixin,View):
    template_name = 'forms/volunteer_education.html'



    def get(self,request):
        form=VolunteerEducationForm()
        return render(request , self.template_name, {'form':form})

    def post(self,request):
        check_exist = VolunteerEducation.objects.filter(
            user=request.user
        ).exists()
        if check_exist:
            messages.warning(request, 'شما قبلاً فرم ثبت‌نام خود را تکمیل کرده‌اید.')
            return redirect('forms:forms')
        form=VolunteerEducationForm(request.POST)
        if form.is_valid():
            user=request.user
            volunteer_edu=VolunteerEducation.objects.create(
                user=user,
                telegram_id=form.cleaned_data['telegram_id'],
                national_code=form.cleaned_data['national_code'],
                email=form.cleaned_data['email'],
                city=form.cleaned_data['city'],
                province=form.cleaned_data['province'],
                has_farhangian_education=form.cleaned_data['has_farhangian_education'],
                teaching_experience=form.cleaned_data['teaching_experience'],
                teach_at_centers=form.cleaned_data['teach_at_centers'],
                teach_online=form.cleaned_data['teach_online'],
                teach_at_hospital=form.cleaned_data['teach_at_hospital'],
                play_with_children=form.cleaned_data['play_with_children'],
                play_therapy=form.cleaned_data['play_therapy'],
                teaching_fields=form.cleaned_data['teaching_fields'],
                commitment_months=form.cleaned_data['commitment_months'],
                birth_date=form.cleaned_data['birth_date'],

            )
            volunteer_edu.save()
            messages.success(request, 'فرم با موفقیت ثبت شد.')
            return redirect("forms:forms")
        else:
            messages.error(request, 'اطلاعات وارد شده نادرست می باشد.')
            return render(request, self.template_name, {'form': form })







