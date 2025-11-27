from django.contrib import admin
from django.contrib.auth import get_user_model

from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

User = get_user_model()

class UserAdmin(BaseUserAdmin):
    list_display = ("id","email","first_name","last_name","role","is_staff")
    ordering = ("id",)
    search_fields = ("email",)
    fieldsets = ((None, {"fields": ("email","password")}), ("Personal", {"fields": ("first_name","last_name","role")}), ("Permissions", {"fields": ("is_staff","is_superuser","groups","user_permissions")}))

admin.site.register(User, UserAdmin)
