from django.test import TestCase

from teammates.forms import TeammateBaseForm


class TeammateFormTests(TestCase):
    def test_name_with_numbers_is_rejected(self):
        form = TeammateBaseForm(data={"name": "Lilly1", "email": "lilly1@example.com"})
        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)
