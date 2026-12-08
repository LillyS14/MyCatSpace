from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from accounts.models import Profile

UserModel = get_user_model()
PASSWORD = "Str0ng-pass-123"


@override_settings(MAILJET_API_KEY=None)
class RegistrationTests(TestCase):
    def test_register_creates_user_and_redirects_to_login(self):
        response = self.client.post(reverse("register"), {
            "username": "new_user",
            "email": "new_user@example.com",
            "password1": PASSWORD,
            "password2": PASSWORD,
        })
        self.assertRedirects(response, reverse("login"))
        self.assertTrue(UserModel.objects.filter(username="new_user").exists())

    def test_register_with_taken_email_fails(self):
        UserModel.objects.create_user("first_user", "same@example.com", PASSWORD)
        response = self.client.post(reverse("register"), {
            "username": "second_user",
            "email": "same@example.com",
            "password1": PASSWORD,
            "password2": PASSWORD,
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(UserModel.objects.filter(username="second_user").exists())

    def test_profile_is_auto_created(self):
        user = UserModel.objects.create_user("cat_lover", "cat_lover@example.com", PASSWORD)
        self.assertTrue(Profile.objects.filter(user=user).exists())


@override_settings(MAILJET_API_KEY=None)
class LoginAndProfileTests(TestCase):
    def setUp(self):
        self.user = UserModel.objects.create_user("cat_lover", "cat_lover@example.com", PASSWORD)

    def test_login_with_correct_password_redirects_home(self):
        response = self.client.post(reverse("login"), {"username": "cat_lover", "password": PASSWORD})
        self.assertRedirects(response, reverse("home"), fetch_redirect_response=False)

    def test_anonymous_user_is_redirected_from_profile(self):
        response = self.client.get(reverse("profile", kwargs={"pk": self.user.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_user_cannot_edit_someone_elses_profile(self):
        other_user = UserModel.objects.create_user("other", "other@example.com", PASSWORD)
        self.client.login(username="other", password=PASSWORD)
        response = self.client.get(reverse("update_profile", kwargs={"pk": self.user.pk}))
        self.assertEqual(response.status_code, 403)


class WelcomeEmailTests(TestCase):
    @override_settings(MAILJET_API_KEY=None)
    @patch("accounts.signals.send_welcome_email")
    def test_no_email_without_mailjet_key(self, mock_send_email):
        UserModel.objects.create_user("cat_lover", "cat_lover@example.com", PASSWORD)
        mock_send_email.assert_not_called()

    @override_settings(MAILJET_API_KEY="fake-key")
    @patch("accounts.signals.send_welcome_email")
    def test_email_is_sent_with_mailjet_key(self, mock_send_email):
        UserModel.objects.create_user("cat_lover", "cat_lover@example.com", PASSWORD)
        mock_send_email.assert_called_once_with("cat_lover@example.com", "cat_lover")
