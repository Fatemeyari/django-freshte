from django.contrib import admin

from .models import VolunteerEducation ,InterviewFeedbackModel , TeachingReportModel

@admin.register(VolunteerEducation)
class VolunteerEducationAdmin(admin.ModelAdmin):
    """
    Admin panel for VolunteerEducation with related user info display.
    """
    list_display = ('get_phone_number','city','province','created_at')
    fields = ('user' , 'telegram_id','national_code' ,'email','city','province','has_farhangian_education',
            'teaching_experience','teach_at_centers','teach_online','teach_at_hospital','play_with_children',
            'play_therapy','teaching_fields','commitment_months','birth_date','created_at','updated_at')
    search_fields = ('user__phone_number',)
    list_filter = ('city','province')
    readonly_fields = ('created_at', 'updated_at')

    @admin.display(description='Phone Number')
    def get_phone_number(self, obj):
        return obj.user.phone_number

@admin.register(InterviewFeedbackModel)
class InterviewFeedbackAdmin(admin.ModelAdmin):
    """
    Admin panel for InterviewFeedback with related user info display.
    """
    list_display = ('get_phone_number','get_user_fullname','get_leader_fullname', 'interview_date')
    fields = ('user' , 'leader','interested_in_center_teaching' ,'interested_in_online_teaching',
              'interested_in_hospital_teaching','interested_in_play_based_activities','interested_in_play_therapy',
              'is_qualified_for_education_team','needs_charity_psychologist_consultation','notes','interview_date',
           )
    search_fields = ('user__phone_number',)
    readonly_fields = ('created_time', 'updated_time')

    @admin.display(description='Phone Number')
    def get_phone_number(self, obj):
        return obj.user.phone_number

    @admin.display(description="User")
    def get_user_fullname(self, obj):
        return obj.user.get_fullname()

    @admin.display(description="Leader")
    def get_leader_fullname(self, obj):
        return obj.leader.get_fullname()


@admin.register(TeachingReportModel)
class TeachingReportAdmin(admin.ModelAdmin):
    """
    Admin panel for TeachingReport with related user info display.
    """
    list_display = ('get_phone_number', 'get_user_fullname', 'get_leader_fullname', 'teaching_date')
    fields = (
        'user',
        'leader',
        'course_name',
        'grade_level',
        'teaching_location',
        'teaching_date',
        'start_time',
        'end_time',
        'notes'
    )
    search_fields = ('user__phone_number',)
    readonly_fields = ('created_time', 'updated_time')

    @admin.display(description='Phone Number')
    def get_phone_number(self, obj):
        return obj.user.phone_number

    @admin.display(description="User")
    def get_user_fullname(self, obj):
        return obj.user.get_fullname()

    @admin.display(description="Leader")
    def get_leader_fullname(self, obj):
        return obj.leader.get_fullname()


