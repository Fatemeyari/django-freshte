from django import forms

from forms.models import VolunteerEducation


class VolunteerEducationForm(forms.ModelForm):
    class Meta:
        model = VolunteerEducation
        fields = [
            'telegram_id',
            'national_code',
            'email',
            'city',
            'province',
            'has_farhangian_education',
            'teaching_experience',
            'teach_at_centers',
            'teach_online',
            'teach_at_hospital',
            'play_with_children',
            'play_therapy',
            'teaching_fields',
            'commitment_months',
            'birth_date',
        ]

        error_messages = {
            'city':{
                "required":"لطفا شهر محل زندگی خود را وارد کنید."
            },
            'province':{
                "required":"لطفا محدوده محل زندگی خود را وارد کنید."
            },

            "email": {
                "invalid": "ایمیل  وارد شده معتبر نیست .",
                "unique": "این ایمیل قبلاً ثبت شده است.",
            },
            "national_code": {
                "unique": "این کد ملی قبلاً ثبت شده است.",
            },
        }
