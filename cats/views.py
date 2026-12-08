from django.contrib.auth.mixins import PermissionRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView
from rest_framework import generics
from rest_framework.permissions import DjangoModelPermissionsOrAnonReadOnly

from cats.forms import CatCreateForm, CatUpdateForm
from cats.models import Cat
from cats.serializers import CatSerializer


# Create your views here.
class CatList(ListView):
    paginate_by = 6

    def get_queryset(self):
        queryset = Cat.objects.prefetch_related("memories")

        q = self.request.GET.get("query", "").strip()
        e = self.request.GET.get("eyes")
        f = self.request.GET.get("fur")

        if q:
            queryset = queryset.filter(Q(name__icontains=q) | Q(description__icontains=q))
        if e:
            queryset = queryset.filter(eyes=e)
        if f:
            queryset = queryset.filter(fur=f)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["eyes_choices"] = Cat.objects.values_list("eyes", flat=True).distinct().order_by("eyes")
        context["fur_choices"] = Cat.objects.values_list("fur", flat=True).distinct().order_by("fur")
        return context


class CreateCat(PermissionRequiredMixin, CreateView):
    model = Cat
    form_class = CatCreateForm
    success_url = reverse_lazy("cats:list")
    template_name = "common/form.html"
    permission_required = "cats.add_cat"


class CatDetail(DetailView):
    queryset = Cat.objects.prefetch_related("memories")


class UpdateCat(PermissionRequiredMixin, UpdateView):
    model = Cat
    form_class = CatUpdateForm
    success_url = reverse_lazy("cats:list")
    template_name = "common/form.html"
    permission_required = "cats.change_cat"


class DeleteCat(PermissionRequiredMixin, DeleteView):
    model = Cat
    success_url = reverse_lazy("cats:list")
    template_name = "common/confirm_delete.html"
    permission_required = "cats.delete_cat"


class CatListCreateAPI(generics.ListCreateAPIView):
    queryset = Cat.objects.all()
    serializer_class = CatSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]


class CatDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cat.objects.all()
    serializer_class = CatSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]
