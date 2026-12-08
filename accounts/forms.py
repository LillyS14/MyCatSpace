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
                      "last_name": "To change your last name later, please contact us.",
                      "email": "To change your email later, please contact us.",
                      "username": "Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only. Cannot be changed later.",
                      }


class ProfileEditForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("nickname", "profile_picture", "bio", "birthday", "social_link", "phone")
        widgets = {
            "social_link": forms.URLInput(attrs={"placeholder": "e.g., https://instagram.com/your-username-here"}),
            "birthday": forms.DateInput(attrs={"type": "date"}),
        }
        error_messages = {
            "phone": {
                "invalid": "Enter a valid phone number (e.g. 0883 555 555) or a number with an international call prefix."}
        }
