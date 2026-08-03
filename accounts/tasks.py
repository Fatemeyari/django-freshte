from accounts.services.otp_service import send_otp

from celery import shared_task

@shared_task
def send_otp_task(phone_number,otp):
    send_otp(phone_number, otp)