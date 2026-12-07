from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.db.models import Avg, Q
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView

from experiences.forms import ExperienceCreateForm, ExperienceUpdateForm
from experiences.models import Experience


# Create your views here.
class ExperienceList(ListView):
    paginate_by = 6

    def get_queryset(self):
        queryset = (Experience.objects.select_related("teammate").prefetch_related("memories")
                    .annotate(avg_rating=Avg("memories__rating")).order_by("-updated_at"))

        if not self.request.user.has_perm("experiences.change_experience"):
            queryset = queryset.filter(is_available=True)

        q = self.request.GET.get("query")

        if q:
            q = q.strip()
            queryset = queryset.filter(
                Q(name__icontains=q) | Q(description__icontains=q) | Q(teammate__name__icontains=q))

        return queryset


class CreateExperience(PermissionRequiredMixin, CreateView):
    model = Experience
    form_class = ExperienceCreateForm
    success_url = reverse_lazy("experiences:list")
    template_name = "common/form.html"
    permission_required = "experiences.add_experience"


class ExperienceDetail(DetailView):
    queryset = Experience.objects.select_related("teammate").prefetch_related("memories", "profiles").annotate(
        avg_rating=Avg("memories__rating"))


class UpdateExperience(PermissionRequiredMixin, UpdateView):
    model = Experience
    form_class = ExperienceUpdateForm
    success_url = reverse_lazy("experiences:list")
    template_name = "common/form.html"
    permission_required = "experiences.change_experience"


class DeleteExperience(PermissionRequiredMixin, DeleteView):
    model = Experience
    success_url = reverse_lazy("experiences:list")
    template_name = "common/confirm_delete.html"
    permission_required = "experiences.delete_experience"


@require_POST
@login_required
def save_unsave_experience(request: HttpRequest, slug: str) -> HttpResponse:
    experience = get_object_or_404(Experience, slug=slug)
    profile = request.user.profile
    if experience.profiles.filter(pk=profile.pk).exists():
        experience.profiles.remove(profile)
    else:
        experience.profiles.add(profile)
    return redirect("experiences:detail", slug=slug)
