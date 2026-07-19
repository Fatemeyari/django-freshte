import secrets
import string

def generate_opt(length=6):
    digits = string.digits
    otp = ''.join(secrets.choice(digits) for _ in range(length))
    return otp

def send_otp(phone_number=None,otp=None):
    print(f"کد تایید {otp} برای شماره {phone_number} ارسال شد.")

