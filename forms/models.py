from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class VolunteerEducation(models.Model):
    user=models.OneToOneField('accounts.UserModel', on_delete=models.CASCADE)
    telegram_id=models.CharField(max_length=255,null=True , blank=True)
    national_code = models.CharField(max_length=10, null=True, blank=True)
    email = models.EmailField(unique=True, null=True, blank=True)
    city = models.CharField(max_length=255, blank=True, null=True)
    province = models.CharField(max_length=255, null=True, blank=True)
    has_farhangian_education=models.BooleanField(default=False)
    teaching_experience=models.BooleanField(default=False)
    teach_at_centers=models.BooleanField(default=False)
    teach_online=models.BooleanField(default=False)
    teach_at_hospital=models.BooleanField(default=False)
    play_with_children=models.BooleanField(default=False)
    play_therapy=models.BooleanField(default=False)
    teaching_fields=models.TextField(null=True, blank=True)
    commitment_months=models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(12)])
    birth_date=models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        ordering=['-created_at']
        verbose_name='Volunteer Education'
        verbose_name_plural='Volunteer Educations'

    def __str__(self):
        return self.user.phone_number

