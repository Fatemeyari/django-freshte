from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import UserModel , ProfileModel



class ProfileInline(admin.StackedInline):
    """
    Inline display of user profile within the user edit page.
    """
    model = ProfileModel
    extra = 0
    readonly_fields = ('created_at', 'updated_at')

@admin.register(UserModel)
class UserModelAdmin(UserAdmin):
    """
    admin panel for UserModel with custom fieldsets and inline profile.
    """
    model = UserModel
    list_display = ('phone_number','is_superuser', 'is_active' , 'is_verified' , 'type')
    list_filter = ('phone_number','is_active','is_verified','type')
    search_fields = ('phone_number',)
    fieldsets = (
        (
        "Authentication",
        {
            "fields": (
                "phone_number",
                "password",
                "fresh_id",

            ),
        },
        ),
        (
            "Personal Information",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "email",
                    "national_code",
                    "educational_degree",
                    "field_of_study",
                    "job",
                    "telegram_id",
                    "contact_source",
                ),
            },
        ),
        (
            "Permissions",
            {
                "fields": (
                    "is_superuser",
                    "is_staff",
                    "is_active",
                    "is_verified",
                ),
            },
        ),
        (
            "Group Permissions",
            {
                "fields": (
                    "groups",
                    "user_permissions",
                    "type",
                           ),
            },
        ),
        (
            "important Date",
            {
                "fields": (
                    "last_login",
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "phone_number",
                "password1",
                "password2",
                "first_name",
                "last_name",
                "email",
                "is_superuser",
                "is_staff",
                "is_active",
                "is_verified",
                "national_code",
                "educational_degree",
                "telegram_id",
                "field_of_study",
                "job",
                "contact_source",
                "type",
            ),
        }),
    )

    readonly_fields = ('fresh_id','created_at', 'updated_at')
    ordering = ('-created_at',)

    inlines = [ProfileInline, ]

@admin.register(ProfileModel)
class ProfileModelAdmin(admin.ModelAdmin):
    """
    Admin panel for ProfileModel with related user info display.
    """
    list_display = ('get_phone_number' , 'get_user_type' , 'city')
    fields = ('user' , 'city','province' ,'address','postal_code','created_at','updated_at')
    search_fields = ('user__phone_number' ,'city' ,'province')
    list_filter = ('user__type' , 'city')
    readonly_fields = ('user','created_at', 'updated_at')

    def get_phone_number(self, obj):
        return obj.user.phone_number
    get_phone_number.short_description = 'Phone number'

    def get_user_type(self, obj):
        return obj.user.type
    get_user_type.short_description = 'User type'
