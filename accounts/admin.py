from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

from accounts.forms import AppUserCreationForm
from accounts.models import Profile


UserModel = get_user_model()


# Register your models here.
@admin.register(UserModel)
class UserModelAdmin(UserAdmin):
    add_form = AppUserCreationForm
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "email", "password1", "password2"),
            },
        ),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "nickname", "created_at", "birthday")
