import secrets
import string

def generate_opt(length=6):
    """
    Generate a secure numeric one-time password (OTP).

    """
    digits = string.digits
    otp = ''.join(secrets.choice(digits) for _ in range(length))
    return otp

def send_otp(phone_number=None,otp=None):
    """
    send the generated OTP to the specific phone number.

    """
    print(f"کد تایید {otp} برای شماره {phone_number} ارسال شد.")

