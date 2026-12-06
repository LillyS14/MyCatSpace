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
        fields = ("content",)
        widgets = {
            "content": forms.Textarea(attrs={"rows": 3, "placeholder": "Share your thoughts...", "aria-label": "Comment"})
        }
        error_messages = {
            "content": {
                "required": "Your comment is empty. Please share a thought first. 🐾",
                "max_length": "Comments can be up to %(limit_value)d characters and yours is %(show_value)d. Please shorten it. 🐾",
            },
        }


class CommentCreateForm(CommentBaseForm):
    pass


class CommentUpdateForm(CommentBaseForm):
    pass


class CommentDeleteForm(DisabledFieldsFormMixin, CommentBaseForm):
    pass
