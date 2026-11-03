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

class TeachingLocationType(models.TextChoices):
    Saraye_Noor="saraye_noor" , "سرای نور"
    Khaneye_Koodake_Naser_Khosrow="khaneye_koodak_naser_khosrow" , "خانه کودک ناصر خسرو"
    Markaze_Hooran="markaze_hooran" , "مرکز هوران"
    Saraye_Yaser = "saraye_yaser", "سرای یاسر"
    Bimarestane_Imam_Khomeini = "bimarestane_imam_khomeini", "بیمارستان امام خمینی"
    Bimarestanee_Mofid = "bimarestane_mofid", "بیمارستان مفید"
    Sarayee_Mehree_Fereshtegan = "sarayee_mehree_fereshtegan", "سرای مهر فرشتگان"
    Khaneye_Pedari = "khaneye_pedari", "خانه پدری"
    Markaze_Yavarane_Omid = "markaze_yavarane_omid", "مرکز یاوران امید"
    Tadrise_Online = "tadrise_online", "تدریس آنلاین"


class TeachingReportModel(models.Model):
    user=models.ForeignKey('accounts.UserModel', on_delete=models.CASCADE,related_name="teaching_reports")
    leader=models.ForeignKey('accounts.UserModel', on_delete=models.PROTECT,related_name="led_teaching_reports")
    course_name=models.CharField(max_length=255)
    grade_level=models.CharField(max_length=255)
    teaching_location=models.CharField(max_length=50,choices=TeachingLocationType.choices)
    teaching_date=models.CharField(max_length=11)
    start_time=models.CharField(max_length=11)
    end_time=models.CharField(max_length=11)
    created_time=models.DateTimeField(auto_now_add=True)
    updated_time=models.DateTimeField(auto_now=True)
    notes=models.TextField(null=True, blank=True)

    class Meta:
        ordering = ['-teaching_date']
        verbose_name = 'Teaching Report'
        verbose_name_plural = 'Teaching Reports'

    def __str__(self):
        return self.user.phone_number


class InterviewFeedbackModel(models.Model):
    user=models.ForeignKey('accounts.UserModel', on_delete=models.CASCADE, related_name='interview_feedbacks')
    leader=models.ForeignKey('accounts.UserModel', on_delete=models.PROTECT,related_name='conducted_interview_feedbacks')
    interested_in_center_teaching=models.BooleanField(default=False)
    interested_in_online_teaching=models.BooleanField(default=False)
    interested_in_hospital_teaching=models.BooleanField(default=False)
    interested_in_play_based_activities=models.BooleanField(default=False)
    interested_in_play_therapy=models.BooleanField(default=False)
    is_qualified_for_education_team=models.BooleanField(default=False)
    needs_charity_psychologist_consultation=models.BooleanField(default=False)
    notes=models.TextField(null=True, blank=True)
    interview_date=models.CharField(max_length=11)
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-interview_date']
        verbose_name = 'Interview Feedback'
        verbose_name_plural = 'Interview Feedbacks'

    def __str__(self):
        return self.user.phone_number

