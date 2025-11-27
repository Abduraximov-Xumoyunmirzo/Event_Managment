from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Qo\'shimcha ma\'lumot', {
            'fields': ('phone_number', 'is_phone_verified', 'sms_verification_code',
                       'profile_image', 'bio')
        }),
    )
    list_display = ['email', 'username', 'first_name', 'last_name', 'phone_number',
                    'is_phone_verified', 'is_active']
    list_filter = BaseUserAdmin.list_filter + ('is_phone_verified',)
    search_fields = ['email', 'phone_number', 'username']