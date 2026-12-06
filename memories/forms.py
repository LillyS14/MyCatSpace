from django import forms

from mycatspace.mixins import StyledFormMixin, DisabledFieldsFormMixin
from memories.models import Memory, Comment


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


class MemoryDeleteForm(DisabledFieldsFormMixin, MemoryBaseForm):
    pass


class CommentBaseForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("content", )


class CommentCreateForm(CommentBaseForm):
    pass


class CommentUpdateForm(CommentBaseForm):
    pass


class CommentDeleteForm(DisabledFieldsFormMixin, CommentBaseForm):
    pass
