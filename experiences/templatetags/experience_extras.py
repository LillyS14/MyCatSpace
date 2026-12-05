from django import template

register = template.Library()


@register.filter
def is_saved_by(experience, user):
    return user.is_authenticated and experience.profiles.filter(pk=user.pk).exists()
