from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import UserModel , ProfileModel

@admin.register(UserModel)
class UserModelAdmin(UserAdmin):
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
                "contact_source",
                "type",
            ),
        }),
    )

    readonly_fields = ('fresh_id','created_at', 'updated_at')
    ordering = ('-created_at',)