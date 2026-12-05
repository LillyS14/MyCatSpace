from cloudinary.models import CloudinaryField
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

from mycatspace.mixins import TimeStampMixin
from mycatspace.validators import validate_birthday


# Create your models here.
class AppUser(AbstractUser):
    email = models.EmailField(unique=True)


UserModel = get_user_model()


# Profile is created automatically for every new user (post_save signal in accounts/signals.py)
class Profile(TimeStampMixin):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE, related_name="profile", primary_key=True)
    nickname = models.CharField(max_length=30, blank=True)
    profile_picture = CloudinaryField(folder="mycatspace/profiles", blank=True, null=True)
    bio = models.TextField(blank=True)
    birthday = models.DateField(blank=True, null=True, validators=[validate_birthday])
    social_link = models.URLField(blank=True)
    phone = PhoneNumberField(region="BG", blank=True, null=True)
    saved_experiences = models.ManyToManyField("experiences.Experience", blank=True, related_name="profiles")

    def __str__(self) -> str:
        return self.user.username

    @property
    def display_name(self) -> str:
        return self.nickname or "Cat Friend"
c