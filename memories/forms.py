from django import forms

from mycatspace.mixins import StyledFormMixin
from memories.models import Memory


class MemoryBaseForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Memory
        fields = ("title", "description", "image", "rating", "experience", "cats")
        help_texts = {
            "rating": "on a scale of 1 to 10",
        }
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Give your memory a title"}),
        }
        error_messages = {
            "title": {"max_length": "Title cannot exceed 30 characters. Share more in description. Thank You! 🐾"},
        }


class MemoryCreateForm(MemoryBaseForm):
    pass


class MemoryUpdateForm(MemoryBaseForm):
    pass


class MemoryDeleteForm(MemoryBaseForm):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.disabled = True
