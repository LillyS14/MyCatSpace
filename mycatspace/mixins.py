import logging

from cloudinary.exceptions import Error as CloudinaryError
from django.db import models
from django import forms

logger = logging.getLogger(__name__)


IMAGE_UPLOAD_ERRORS = (CloudinaryError, ValueError)
IMAGE_UPLOAD_ERROR_MESSAGE = (
    "We're so sorry, our image service is having a cat nap right now 😿 and your picture couldn't be uploaded. "
    "Please try again a bit later, or save without an image for now."
)


class ImageUploadErrorMixin:
    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except IMAGE_UPLOAD_ERRORS:
            logger.exception("Image upload failed")
            form.add_error(None, IMAGE_UPLOAD_ERROR_MESSAGE)
            return self.form_invalid(form)


class TimeStampMixin(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class StyledFormMixin:
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if field.required:
                field.label += "*"
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({"class": "form-control"})


class DisabledFieldsFormMixin:
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.disabled = True
