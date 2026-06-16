from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['id', 'username', 'real_name', 'email', 'phone', 'role', 'status', 'created_at']
    list_filter = ['role', 'status']
    search_fields = ['username', 'real_name', 'email', 'phone']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('额外信息', {'fields': ('real_name', 'phone', 'role', 'status')}),
    )
