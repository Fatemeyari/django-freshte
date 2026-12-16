from django.shortcuts import render , redirect
from django.urls import reverse_lazy
from django.views.generic import View
from django.contrib.auth.views import LoginView , LogoutView
from django.contrib import messages
from django.core.cache import cache
from django.contrib.auth.hashers import make_password


from .forms import SignUpForm, VerifySignUpOTPForm , LoginForm , ForgotPasswordForm , ChangePassword
from .models import UserModel
from accounts.services.otp_service import generate_opt
from accounts.tasks import send_otp_task

class SignUpView(View):
    """
    Register a new user and send an OTP for verification
    """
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
                return render(request, self.template_name, {"form": form})
            else:
                user_otp=generate_opt()
                user_data={
                    "phone_number": phone_number,
                    "first_name": form.cleaned_data["first_name"],
                    "last_name": form.cleaned_data["last_name"],
                    "email": form.cleaned_data["email"],
                    "national_code": form.cleaned_data["national_code"],
                    "educational_degree": form.cleaned_data["educational_degree"],
                    "field_of_study": form.cleaned_data["field_of_study"],
                    "job": form.cleaned_data["job"],
                    "telegram_id": form.cleaned_data["telegram_id"],
                    "contact_source": form.cleaned_data["contact_source"],
                    "password": make_password(form.cleaned_data["password"]),
                    "user_otp": user_otp,
                }
                cache.set(f"signup:{phone_number}", user_data , timeout=120)
                try:
                    send_otp_task.delay(phone_number=phone_number,otp=user_otp)
                except Exception as e:
                    cache.delete(f"signup:{phone_number}")
                    messages.error(request, 'ارسال کد تایید با خطا مواجه شد.')
                    return render(request, self.template_name, {"form": form})
                request.session["signup_phone"]=form.cleaned_data["phone_number"]
                return redirect("accounts:verify-signup")
        messages.error(request, 'اطلاعات وارد شده نادرست میباشد.')
        return render(request , self.template_name , {"form":form})

class VerifySignUpOTPView(View):
    """
    Verify the OTP and complete user registration.
    """
    template_name='accounts/verify_signup.html'
    def get(self , request):
        phone_number = request.session.get("signup_phone")
        if not phone_number:
            messages.error(request, "ابتدا ثبت نام را انجام دهید.")
            return redirect("accounts:signup")

        form=VerifySignUpOTPForm()
        return render(request , self.template_name , {"form":form,"phone_number": phone_number})

    def post(self,request):
        form=VerifySignUpOTPForm(request.POST)
        phone_number = request.session.get("signup_phone")
        if not phone_number:
            messages.error(request, "ابتدا ثبت نام را انجام دهید.")
            return redirect("accounts:signup")
        if form.is_valid():
            otp=form.cleaned_data["otp"]
            user_data=cache.get(f"signup:{phone_number}")
            if not user_data:
                messages.error(request, 'کد تایید منقضی شده است.')
                return redirect("accounts:signup")
            if otp != user_data["user_otp"]:
                form.add_error("otp", 'کد تایید اشتباه است.')
                return render(request , self.template_name , {"form":form , "phone_number":phone_number})
            else:
                user_data.pop("user_otp" , None)
                UserModel.objects.create(**user_data , is_verified=True)
                cache.delete(f"signup:{phone_number}")
                request.session.pop("signup_phone", None)
                messages.success(request, 'ثبت نام با موفقیت انجام شد.')
                return redirect("website:home")
        return render(request, self.template_name, {"form": form, "phone_number":phone_number})

class ResendVerifySignUpOTPView(View):
    """
    Resend a new OTP code for signup verification.
    """
    template_name='accounts/verify_signup.html'

    def post(self , request):
        phone_number = request.session.get("signup_phone")
        if not phone_number:
            messages.error(request, "ابتدا ثبت نام را انجام دهید.")
            return redirect("accounts:signup")

        user_data = cache.get(f"signup:{phone_number}")
        if not user_data:
            messages.error(request, 'کد تایید منقضی شده است.')
            return redirect("accounts:signup")
        otp=generate_opt()
        try:
            send_otp_task.delay(phone_number=phone_number, otp=otp)
        except Exception as e:
            messages.error(request, 'ارسال کد تایید با خطا مواجه شد.')
            return redirect("accounts:verify-signup")

        user_data["user_otp"]=otp
        cache.set(f"signup:{phone_number}",user_data , timeout=120)
        messages.success(request, "کد جدید ارسال شد.")
        return redirect("accounts:verify-signup")

class UserLoginView(LoginView):
    """
    Authenticates users and allows login only for verified accounts.
    """
    form_class = LoginForm
    template_name = 'accounts/login.html'
    def form_valid(self, form):
        user=form.get_user()
        if not user.is_verified:
            form.add_error(None, 'لطفاً ابتدا حساب کاربری خود را تأیید کنید.')
            return self.form_invalid(form)

        return super().form_valid(form)
    def get_success_url(self):
        return reverse_lazy('website:home')


class ForgotPasswordView(View):
    """
    Handle forgot password requests and send an OTP to the user's phone number.
    """
    template_name='accounts/forgot_password.html'

    def get(self, request):
        form=ForgotPasswordForm()
        return render(request,self.template_name , {"form":form})

    def post(self, request):
        form=ForgotPasswordForm(request.POST)
        request.session.pop("password_reset_verified", None)
        request.session.pop("user_phone_number", None)
        if form.is_valid():
            try:
                user=UserModel.objects.get(phone_number=form.cleaned_data["phone_number"])
            except UserModel.DoesNotExist:
                messages.error(request, 'کاربری با این شماره تلفن وجود ندارد.')
                return redirect("accounts:signup")
            else:
                phone_number = form.cleaned_data["phone_number"]
                request.session["user_phone_number"]=phone_number
                user_otp=generate_opt()
                try:
                    send_otp_task.delay(phone_number=phone_number, otp=user_otp)
                except Exception as e:
                    messages.error(request, 'ارسال کد تایید با خطا مواجه شد.')
                    return redirect("accounts:forgot-password")
                user_data={
                    "phone_number":phone_number,
                    "user_otp":user_otp,
                }
                cache.set(f"forgot_password:{phone_number}",user_data , timeout=120)
                messages.success(request, 'کد تایید برای شما ارسال شد.')
                return redirect("accounts:send-forgot-password-otp")

class SendForgotOTPView(View):
    """
    Verify the OTP sent to the user for the forgot password
    """
    template_name = 'accounts/send-forgot-password-otp.html'

    def get(self, request):
        phone_number = request.session.get("user_phone_number")

        if not phone_number:
            messages.error(request, "ابتدا فرایند بازیابی رمز عبور را انجام دهید.")
            return redirect("accounts:forgot-password")

        user_data = cache.get(f"forgot_password:{phone_number}")

        if not user_data:
            messages.error(request, "کد تأیید منقضی شده است.")
            return redirect("accounts:forgot-password")

        form = VerifySignUpOTPForm()
        return render(request, self.template_name, {"form": form})

    def post(self , request):
        form = VerifySignUpOTPForm(request.POST)
        phone_number=request.session.get("user_phone_number")
        if not phone_number:
            messages.error(request, "ابتدا فرایند بازیابی رمز عبور را انجام دهید.")
            return redirect("accounts:forgot-password")
        user_data=cache.get(f"forgot_password:{phone_number}")
        if not user_data:
            messages.error(request, 'کد تایید منقضی شده است.')
            return redirect("accounts:forgot-password")
        else:
            if form.is_valid():
                otp=form.cleaned_data["otp"]
                if user_data["user_otp"] != otp:
                    form.add_error("otp", 'کد تایید وارد شده نادرست میباشد.')
                    return render(request,self.template_name,{"form": form})
                else:
                    request.session["password_reset_verified"] = True
                    cache.delete(f"forgot_password:{phone_number}")
                    return redirect("accounts:change-password")
        return render(request, self.template_name,{"form": form})

class ResendForgotPasswordOTPView(View):
    """
    Generate and resend a new OTP for the forgot password process.
    """
    template_name='accounts/send-forgot-password-otp.html'
    def post(self , request):
        form=VerifySignUpOTPForm()
        phone_number=request.session.get("user_phone_number")
        if not phone_number:
            messages.error(request, "مجددا تلاش کنید.")
            return redirect("accounts:forgot-password")
        else:
            otp=generate_opt()
            user_data=cache.get(f"forgot_password:{phone_number}")
            if not user_data:
                messages.error(request, 'کد تایید منقضی شده است.')
                return redirect("accounts:forgot-password")
            try:
                send_otp_task.delay(phone_number=phone_number, otp=otp)
            except Exception as e:
                messages.error(request, 'ارسال کد تایید با خططا مواجه شد.')
                return redirect("accounts:send-forgot-password-otp")

            user_data["user_otp"] = otp
            cache.set(f"forgot_password:{phone_number}", user_data, timeout=120)
            messages.success(request, 'کد تایید با موفقیت ارسال شد.')
            return redirect("accounts:send-forgot-password-otp")


class ChangePasswordView(View):
    """
    Change the password for the user identified by their phone number.
    """
    template_name='accounts/change_password.html'

    def get(self , request):
        phone_number = request.session.get("user_phone_number")


        if not phone_number or not request.session.get("password_reset_verified"):
            messages.error(request, "ابتدا کد تأیید را وارد کنید.")
            return redirect("accounts:forgot-password")

        form = ChangePassword()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form=ChangePassword(request.POST)
        phone_number=request.session.get("user_phone_number")
        password_reset_verified= request.session.get("password_reset_verified")
        if not phone_number or not password_reset_verified:
            messages.error(request,"ابتدا کد تایید را وارد کنید")
            return redirect("accounts:forgot-password")
        if form.is_valid():
            try:
                user_obj = UserModel.objects.get(phone_number=phone_number)
            except UserModel.DoesNotExist:
                messages.error(request , "کاربر مورد نظر پیدا نشد.")
                return redirect("accounts:forgot-password")
            user_obj.set_password(form.cleaned_data["password"])
            user_obj.save()
            messages.success(request, 'رمز عبور با موفقیت تغییر یافت.')
            request.session.pop("user_phone_number", None)
            request.session.pop("password_reset_verified", None)
            return redirect("accounts:login")
        else:
            messages.error(request, "مجددا تلاش کنید.")
            return render(request,self.template_name,{"form": form})



class UserLogoutView(LogoutView):
    """
    Logs out the authenticated user and redirects to the sign-up page.
    """
    next_page = reverse_lazy('website:home')


