from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase, override_settings
from django.urls import reverse

from memories.models import Memory

UserModel = get_user_model()
PASSWORD = "Str0ng-pass-123"


@override_settings(MAILJET_API_KEY=None)
class MemoryTests(TestCase):
    fixtures = ["groups.json"]

    def setUp(self):
        self.moderator = UserModel.objects.create_user("moderator", "moderator@example.com", PASSWORD)
        self.moderator.groups.add(Group.objects.get(name="Moderators"))
        self.author = UserModel.objects.create_user("author", "author@example.com", PASSWORD)
        self.other_user = UserModel.objects.create_user("other", "other@example.com", PASSWORD)
        self.memory = Memory.objects.create(title="Purrfect day", author=self.author)

    def test_anonymous_user_is_redirected_from_create(self):
        response = self.client.get(reverse("memories:create"))
        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_creates_memory_as_author(self):
        self.client.login(username="other", password=PASSWORD)
        response = self.client.post(reverse("memories:create"), {"title": "Everlasting"})
        self.assertRedirects(response, reverse("memories:list"))
        self.assertEqual(Memory.objects.get(title="Everlasting").author, self.other_user)

    def test_other_user_cannot_edit_memory(self):
        self.client.login(username="other", password=PASSWORD)
        response = self.client.get(reverse("memories:update", kwargs={"pk": self.memory.pk}))
        self.assertEqual(response.status_code, 403)

    def test_moderator_can_edit_any_memory(self):
        self.client.login(username="moderator", password=PASSWORD)
        response = self.client.get(reverse("memories:update", kwargs={"pk": self.memory.pk}))
        self.assertEqual(response.status_code, 200)
