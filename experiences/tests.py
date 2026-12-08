from django.test import TestCase
from django.urls import reverse

from experiences.forms import ExperienceCreateForm
from experiences.models import Experience


class ExperienceSlugTests(TestCase):
    def test_slug_is_created_from_name_and_pk(self):
        experience = Experience.objects.create(name="Cat Yoga", price=10)
        self.assertEqual(experience.slug, f"cat-yoga-{experience.pk}")

    def test_slug_changes_when_name_changes(self):
        experience = Experience.objects.create(name="Cat Yoga", price=10)
        experience.name = "Cat Cafe"
        experience.save()
        self.assertEqual(experience.slug, f"cat-cafe-{experience.pk}")

    def test_detail_page_opens_by_slug(self):
        experience = Experience.objects.create(name="Cat Yoga", price=10)
        response = self.client.get(reverse("experiences:detail", kwargs={"slug": experience.slug}))
        self.assertEqual(response.status_code, 200)


class ExperienceFormTests(TestCase):
    def test_available_experience_needs_a_teammate(self):
        form = ExperienceCreateForm(data={"name": "Cat Yoga", "price": "10", "is_available": True})
        self.assertFalse(form.is_valid())
        self.assertIn("A leading teammate is required for an available experience.", form.non_field_errors())
