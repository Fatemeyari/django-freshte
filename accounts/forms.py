from django import forms
from django.contrib.auth.forms import AuthenticationForm

from .models import UserModel

class SignUpForm(forms.ModelForm):
    password=forms.CharField(label="رمز عبور",widget=forms.PasswordInput(
        attrs={"placeholder":"رمز عبور",
               "inputmode": "numeric"}
    ))
    confirm_password=forms.CharField(label="تکرار رمز عبور",widget=forms.PasswordInput(
        attrs={"placeholder":"تکرار رمز عبور",
               "inputmode": "numeric"}
    ))
    class Meta:
        model=UserModel
        fields=['first_name', 'last_name','phone_number','email','national_code','educational_degree',
                'field_of_study','telegram_id','contact_source','password','confirm_password']



    def clean(self):
        cleaned_data=super().clean()
        password=cleaned_data.get("password")
        confirm_password=cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password :
            raise forms.ValidationError("رمز های وارد شده یکسان نیستند.")
        return cleaned_data


