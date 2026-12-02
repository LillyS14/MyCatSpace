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

class Profile(TimeStampMixin):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE, related_name="profile", primary_key=True)
    nickname = models.CharField(max_length=30, blank=True)
    profile_picture = CloudinaryField(blank=True, null=True)
    bio = models.TextField(blank=True)
    birthday = models.DateField(blank=True, null=True, validators=[validate_birthday])
    phone = PhoneNumberField(region="BG", blank=True, null=True)

    def __str__(self) -> str:
        return self.user.username
