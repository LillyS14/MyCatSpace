import logging

from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import redirect_to_login
from django.http import HttpRequest, HttpResponse, HttpResponseForbidden
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import DeleteView

from accounts.forms import ProfileEditForm, AppUserCreationForm
from accounts.models import Profile
from mycatspace.mixins import IMAGE_UPLOAD_ERRORS, IMAGE_UPLOAD_ERROR_MESSAGE

logger = logging.getLogger(__name__)


# Create your views here.
def register(request: HttpRequest) -> HttpResponse:
    form = AppUserCreationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("login")

    return render(request, template_name="common/form.html", context={"form": form})


def profile_view(request: HttpRequest, pk: int) -> HttpResponse:
    if not request.user.is_authenticated:
        return redirect_to_login(next=request.get_full_path())

    profile = get_object_or_404(Profile.objects.select_related("user").prefetch_related("saved_experiences"), pk=pk)
    return render(request, "registration/profile.html", {"profile": profile})


def profile_update(request: HttpRequest, pk: int) -> HttpResponse:
    if not request.user.is_authenticated:
        return redirect_to_login(next=request.get_full_path())

    profile = get_object_or_404(Profile.objects.select_related("user"), pk=pk)

    if not (request.user == profile.user or request.user.has_perm("accounts.change_profile")):
        return HttpResponseForbidden()

    form = ProfileEditForm(request.POST or None, request.FILES or None, instance=profile)

    if form.is_valid():
        try:
            form.save()
        except IMAGE_UPLOAD_ERRORS:
            logger.exception("Profile picture upload failed for profile %s", pk)
            form.add_error(None, IMAGE_UPLOAD_ERROR_MESSAGE)
        else:
            return redirect("profile", pk=pk)

    return render(request, "common/form.html", {"form": form})


class DeleteUser(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = get_user_model()
    success_url = reverse_lazy("home")
    template_name = "common/confirm_delete.html"

    def test_func(self):
        return self.get_object() == self.request.user or self.request.user.has_perm("accounts.delete_appuser")
