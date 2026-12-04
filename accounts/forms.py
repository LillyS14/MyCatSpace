from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from accounts.models import Profile
from mycatspace.mixins import StyledFormMixin

UserModel = get_user_model()


class AppUserCreationForm(StyledFormMixin, UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UserModel
        fields = ("username", "email", "first_name", "last_name")
        help_texts = {"first_name": "To change your first name later, please contact us.",
                      "last_name": "To change your last name later, please contact us."}


class ProfileEditForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("nickname", "profile_picture", "bio", "birthday", "social_link")
        widgets = {
            "social_link": forms.URLInput(attrs={"placeholder": "e.g., https://instagram.com/your-username-here"}),
        }
