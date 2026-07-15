import secrets
import string

def generate_opt(length=6):
    digits = string.digits
    otp = ''.join(secrets.choice(digits) for _ in range(length))
    return otp