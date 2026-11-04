from django.contrib.auth.forms import PasswordChangeForm
from django.utils.translation import gettext_lazy as _
from django import forms

from accounts.models import UserModel,ProfileModel
from forms.models import InterviewFeedbackModel  , TeachingReportModel

class AdminSecurityEditForm(PasswordChangeForm):
    error_messages = {
        "password_incorrect": _(
            "پسورد قدیمی شما نادرست است. لطفا دوباره تلاش کنید."

        ),
        "password_mismatch": _(
            "دو پسورد ورودی با هم مطابقت ندارند."

        )
    }

class AdminProfileEditForm1(forms.ModelForm):
    phone_number = forms.CharField(disabled=True)
    class Meta:
        model=UserModel
        fields=['first_name','last_name','phone_number','email','national_code','educational_degree','telegram_id',
                'field_of_study','job','contact_source']

        labels = {
            'first_name': 'نام',
            'last_name': 'نام خانوادگی',
            'phone_number':'شماره تلفن ',
            'email': 'آدرس ایمیل',
            'national_code': 'کد ملی',
            'educational_degree': 'مدرک تحصیلی',
            'telegram_id': 'شناسه تلگرام',
            'field_of_study': 'رشته تحصیلی',
            'job': 'شغل',
            'contact_source': 'نحوه آشنایی',
        }

class AdminProfileEditForm2(forms.ModelForm):
    class Meta:
        model=ProfileModel
        fields=['city','province','address','postal_code']

        labels = {
            'city': 'شهر',
            'province': 'استان',
            'address': 'آدرس محل سکونت',
            'postal_code': 'کد پستی',
        }

class AdminDetailUserForm(forms.ModelForm):
    class Meta:
        model = UserModel
        fields = ['type']

        labels = {
            'type': 'نوع کاربر',
        }


class AdminInterviewFeedbackForm(forms.ModelForm):
        class Meta:
            model = InterviewFeedbackModel
            fields = [
                'interested_in_center_teaching',
                'interested_in_online_teaching',
                'interested_in_hospital_teaching',
                'interested_in_play_based_activities',
                'interested_in_play_therapy',
                'is_qualified_for_education_team',
                'needs_charity_psychologist_consultation',
                'notes',
                'interview_date',
            ]

class AdminTeachingReportForm(forms.ModelForm):
    class Meta:
        model=TeachingReportModel
        fields=[
                'course_name',
                'grade_level',
                'teaching_location',
                'teaching_date',
                'start_time',
                'end_time',
                'notes',
                ]
