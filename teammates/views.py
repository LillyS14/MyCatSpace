from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView

from teammates.forms import TeammateBaseForm
from teammates.models import Teammate


# Create your views here.
class TeammateList(ListView):
    model = Teammate


class CreateTeammate(PermissionRequiredMixin, CreateView):
    model = Teammate
    form_class = TeammateBaseForm
    success_url = reverse_lazy("teammates:list")
    template_name = "common/form.html"
    permission_required = "teammates.add_teammate"


class TeammateDetail(DetailView):
    queryset = Teammate.objects.prefetch_related("experiences")


class UpdateTeammate(PermissionRequiredMixin, UpdateView):
    model = Teammate
    form_class = TeammateBaseForm
    success_url = reverse_lazy("teammates:list")
    template_name = "common/form.html"
    permission_required = "teammates.change_teammate"


class DeleteTeammate(PermissionRequiredMixin, DeleteView):
    model = Teammate
    success_url = reverse_lazy("teammates:list")
    template_name = "common/confirm_delete.html"
    permission_required = "teammates.delete_teammate"

    def form_valid(self, form):
        self.object.experiences.update(is_available=False)
        return super().form_valid(form)
