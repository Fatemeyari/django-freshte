from django.shortcuts import render , redirect
from django.views.generic import View, TemplateView
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.core.cache import cache
from django.contrib.auth.hashers import make_password


from .forms import SignUpForm
from .models import UserModel
from accounts.services.otp_service import generate_opt


class SignUpView(View):
    template_name='accounts/signup.html'
    def get(self , request):
        form=SignUpForm()
        return render(request , self.template_name, {"form":form})

    def post(self, request):
        form=SignUpForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data["phone_number"]
            user_exists = UserModel.objects.filter(phone_number=phone_number).exists()
            if user_exists:
                messages.error(request, 'این شماره تلفن قبلا ثبت شده است.')
            else:
                user_otp=generate_opt()
                user_data={
                    "phone_number": phone_number,
                    "first_name": form.cleaned_data["first_name"],
                    "last_name": form.cleaned_data["last_name"],
                    "email": form.cleaned_data["email"],
                    "national_code": form.cleaned_data["national_code"],
                    "educational_degree": form.cleaned_data["educational_degree"],
                    "telegram_id": form.cleaned_data["telegram_id"],
                    "contact_source": form.cleaned_data["contact_source"],
                    "password": make_password(form.cleaned_data["password"]),
                    "user_otp": user_otp,
                }
                cache.set(f"signup:{phone_number}", user_data , timeout=120)
                return redirect("accounts/verify_signup.html")

        messages.error(request, 'اطلاعات وارد شده نادرست میباشد.')
        return render(request , self.template_name , {"form":form})







