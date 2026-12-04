from django.contrib.auth.views import redirect_to_login
from django.http import HttpRequest, HttpResponse, HttpResponseForbidden
from django.shortcuts import render, get_object_or_404, redirect

from accounts.forms import ProfileEditForm, AppUserCreationForm
from accounts.models import Profile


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

    if not(request.user == profile.user or request.user.is_staff):
        return HttpResponseForbidden()

    form = ProfileEditForm(request.POST or None, request.FILES or None, instance=profile)

    if form.is_valid():
        form.save()
        return redirect("profile", pk=pk)

    return render(request, "common/form.html", {"form": form})
