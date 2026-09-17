from django.contrib import admin

from .models import VolunteerEducation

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
