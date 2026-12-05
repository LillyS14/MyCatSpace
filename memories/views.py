from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView
from django.contrib import messages

from memories.forms import MemoryCreateForm, MemoryUpdateForm, MemoryDeleteForm
from memories.models import Memory


# Create your views here.
class MemoryList(ListView):
    queryset = Memory.objects.select_related("experience", "author__profile").prefetch_related("cats")
    paginate_by = 3


class CreateMemory(LoginRequiredMixin, CreateView):
    model = Memory
    form_class = MemoryCreateForm
    template_name = "common/form.html"
    success_url = reverse_lazy("memories:list")

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, "Memory added successfully.")
        return super().form_valid(form)


class MemoryDetail(DetailView):
    queryset = Memory.objects.select_related("experience", "author__profile").prefetch_related("cats")


class UpdateMemory(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Memory
    form_class = MemoryUpdateForm
    success_url = reverse_lazy("memories:list")
    template_name = "common/form.html"

    def form_valid(self, form):
        messages.success(self.request, f"Memory {self.object} updated successfully.")
        return super().form_valid(form)

    def test_func(self):
        return self.get_object().author == self.request.user or self.request.user.is_staff


class DeleteMemory(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Memory
    success_url = reverse_lazy("memories:list")
    template_name = "memories/memory_delete_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = MemoryDeleteForm(instance=self.object)
        return context

    def test_func(self):
        return self.get_object().author == self.request.user or self.request.user.is_staff
