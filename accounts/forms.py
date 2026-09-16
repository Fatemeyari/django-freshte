from django import forms
from django.contrib.auth.forms import AuthenticationForm

from .models import UserModel

class SignUpForm(forms.ModelForm):
    """
    Form for user registration.
    """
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
                'field_of_study','job','telegram_id','contact_source','password','confirm_password']
        error_messages={
            "first_name":{
                "required":"لطفا نام خود را وارد کنید.",
            },

            "last_name": {
                "required": "لطفا نام خانوادگی  خود را وارد کنید.",
            },

            "phone_number": {
                "required": "لطفا شماره تلفن خود را وارد کنید.",
                "invalid": "شماره تلفن  وارد شده معتبر نیست .",
                "unique": "این شماره تلفن قبلاً ثبت شده است.",
            },
            "email": {
                "invalid": "ایمیل  وارد شده معتبر نیست .",
                "unique": "این ایمیل قبلاً ثبت شده است.",
            },
            "national_code": {
                "unique": "این کد ملی قبلاً ثبت شده است.",
            },
            "educational_degree": {
                "required": "لطفا مدرک تحصیلی خود را وارد کنید.",
            },

            "field_of_study": {
                "required": "لطفا رشته تحصیلی خود را وارد کنید.",
            },

            "job": {
                "required": "لطفا شغل خود را وارد کنید.",
            },

            "contact_source": {
                "required": "لطفا نحوه آشنایی خود را وارد کنید.",
            },

            "password": {
                "required": "لطفا رمز عبور خود را وارد کنید.",
            },

            "confirm_password": {
                "required": "لطفا تکرار رمز عبور خود را وارد کنید.",
            },

        }
    def clean(self):
        cleaned_data=super().clean()
        password=cleaned_data.get("password")
        confirm_password=cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password :
            self.add_error(
                "confirm_password",
                "رمزهای عبور وارد شده یکسان نیستند."
            )
        return cleaned_data


class VerifySignUpOTPForm(forms.Form):
    """
    Form for verifying the signup OTP.
    """
    otp = forms.CharField(label="کد تایید",max_length=6 ,
                          error_messages={
                              "required": "لطفاً کد تایید را وارد کنید.",
                          },
                          widget=forms.TextInput(
                              attrs=
                              {
                                  "placeholder":"کد تایید را وارد کنید",
                                  "autocomplete":"one-time-code",
                                  "inputmode": "numeric"
                              }
                          ))


class LoginForm(AuthenticationForm):
    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)


class ForgotPasswordForm(forms.Form):
    phone_number = forms.CharField(max_length=12 , required=True ,
                                   error_messages=
                                   {
                                       "required":"لطفا شماره تلفن خود را وارد کنید.",
                                   })



class ChangePassword(forms.Form):

    password = forms.CharField(label="رمز عبور", widget=forms.PasswordInput(
        attrs={"placeholder": "رمز عبور",
               "inputmode": "numeric"}
    ))
    confirm_password = forms.CharField(label="تکرار رمز عبور", widget=forms.PasswordInput(
        attrs={"placeholder": "تکرار رمز عبور",
               "inputmode": "numeric"}
    ))

    error_messages = {
        "password": {
            "required": "لطفا رمز عبور خود را وارد کنید.",
        },

        "confirm_password": {
            "required": "لطفا تکرار رمز عبور خود را وارد کنید.",
        },

    }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            self.add_error(
                "confirm_password",
                "رمزهای عبور وارد شده یکسان نیستند."
            )
        return cleaned_data

