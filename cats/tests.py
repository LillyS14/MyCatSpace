from datetime import timedelta

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from cats.models import Cat
from mycatspace.validators import validate_birthday

UserModel = get_user_model()
PASSWORD = "Str0ng-pass-123"


class BirthdayValidatorTests(TestCase):
    def test_future_birthday_is_rejected(self):
        tomorrow = timezone.localdate() + timedelta(days=1)
        with self.assertRaises(ValidationError):
            validate_birthday(tomorrow)

    def test_today_is_accepted(self):
        validate_birthday(timezone.localdate())


@override_settings(MAILJET_API_KEY=None)
class CatRoleTests(TestCase):
    fixtures = ["groups.json"]

    def setUp(self):
        self.user = UserModel.objects.create_user("regular", "regular@example.com", PASSWORD)
        self.manager = UserModel.objects.create_user("manager", "manager@example.com", PASSWORD)
        self.manager.groups.add(Group.objects.get(name="Managers"))

    def test_cat_list_returns_200(self):
        response = self.client.get(reverse("cats:list"))
        self.assertEqual(response.status_code, 200)

    def test_anonymous_user_is_redirected_from_create(self):
        response = self.client.get(reverse("cats:create"))
        self.assertEqual(response.status_code, 302)

    def test_regular_user_cannot_create_cat(self):
        self.client.login(username="regular", password=PASSWORD)
        response = self.client.get(reverse("cats:create"))
        self.assertEqual(response.status_code, 403)

    def test_manager_can_create_cat(self):
        self.client.login(username="manager", password=PASSWORD)
        response = self.client.get(reverse("cats:create"))
        self.assertEqual(response.status_code, 200)


@override_settings(MAILJET_API_KEY=None)
class CatApiTests(TestCase):
    fixtures = ["groups.json"]

    def setUp(self):
        self.cat_data = {"name": "Whiskers", "eyes": "Green", "fur": "Tabby"}
        self.manager = UserModel.objects.create_user("manager", "manager@example.com", PASSWORD)
        self.manager.groups.add(Group.objects.get(name="Managers"))

    def test_anyone_can_read_the_api(self):
        response = self.client.get(reverse("cats:api_list"))
        self.assertEqual(response.status_code, 200)

    def test_anonymous_user_cannot_create_cat_via_api(self):
        response = self.client.post(reverse("cats:api_list"), self.cat_data)
        self.assertEqual(response.status_code, 403)
        self.assertFalse(Cat.objects.exists())

    def test_manager_can_create_cat_via_api(self):
        self.client.login(username="manager", password=PASSWORD)
        response = self.client.post(reverse("cats:api_list"), self.cat_data)
        self.assertEqual(response.status_code, 201)
        self.assertTrue(Cat.objects.filter(name="Whiskers").exists())
