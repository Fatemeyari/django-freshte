from django.shortcuts import render
from django.views.generic import View
from django.contrib import messages

from .forms import SignUpForm
from .models import UserModel
class SignUpView(View):
    template_name='accounts/signup.html'
    def get(self , request):
        form=SignUpForm()
        return render(request , self.template_name, {"form":form})

    def post(self, request):
        form=SignUpForm(request.POST)
        if form.is_valid():
            first_name=form.cleaned_data["first_name"]
            last_name = form.cleaned_data["last_name"]
            phone_number = form.cleaned_data["phone_number"]
            email = form.cleaned_data["email"]
            national_code = form.cleaned_data["national_code"]
            educational_degree = form.cleaned_data["educational_degree"]
            telegram_id = form.cleaned_data["telegram_id"]
            contact_source = form.cleaned_data["contact_source"]
            password = form.cleaned_data["password"]
            confirm_password = form.cleaned_data["confirm_password"]

            user=UserModel.objects.filter(phone_number=phone_number).exists()
            if user:
                messages.error(request, 'این شماره تلفن قبلا ثبت شده است.')
            else:
                user=UserModel.objects.create(
                    is_active=True,
                    is_verified=False,
                    first_name=first_name,
                    last_name=last_name,
                    phone_number=phone_number,
                    email=email,
                    national_code=national_code,
                    educational_degree=educational_degree,
                    telegram_id=telegram_id,
                    contact_source=contact_source,
                )
                user.set_password(password)
                user.save()
                messages.success(request, 'اکانت شما با موفقیت ساخته شد.')
                return render(request, self.template_name, {"form": form})
        messages.error(request, 'اطلاعات وارد شده نادرست میباشد.')
        return render(request , self.template_name , {"form":form})







