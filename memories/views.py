from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin

from memories.forms import MemoryCreateForm, MemoryUpdateForm, MemoryDeleteForm, CommentCreateForm, CommentUpdateForm, \
    CommentDeleteForm
from memories.models import Memory, Comment
from mycatspace.mixins import ImageUploadErrorMixin


# Create your views here.
class MemoryList(ListView):
    queryset = Memory.objects.select_related("experience", "author__profile").prefetch_related("cats")
    paginate_by = 3


class CreateMemory(LoginRequiredMixin, ImageUploadErrorMixin, SuccessMessageMixin, CreateView):
    model = Memory
    form_class = MemoryCreateForm
    template_name = "common/form.html"
    success_url = reverse_lazy("memories:list")
    success_message = "Memory added successfully."

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class MemoryDetail(DetailView):
    queryset = Memory.objects.select_related("experience", "author__profile").prefetch_related(
        "cats", Prefetch("comments", queryset=Comment.objects.select_related("author__profile")))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comment_form"] = CommentCreateForm()
        return context


class UpdateMemory(LoginRequiredMixin, UserPassesTestMixin, ImageUploadErrorMixin, SuccessMessageMixin, UpdateView):
    model = Memory
    form_class = MemoryUpdateForm
    success_url = reverse_lazy("memories:list")
    template_name = "common/form.html"

    def get_success_message(self, cleaned_data):
        return f"Memory {self.object} updated successfully."

    def test_func(self):
        return self.get_object().author == self.request.user or self.request.user.has_perm("memories.change_memory")


class DeleteMemory(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Memory
    success_url = reverse_lazy("memories:list")
    template_name = "common/delete_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = MemoryDeleteForm(instance=self.object)
        return context

    def test_func(self):
        return self.get_object().author == self.request.user or self.request.user.has_perm("memories.delete_memory")


class CreateComment(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentCreateForm
    template_name = "common/form.html"

    def form_valid(self, form):
        form.instance.memory = get_object_or_404(Memory, pk=self.kwargs["pk"])
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("memories:detail", kwargs={"pk": self.object.memory.pk})


class UpdateComment(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Comment
    form_class = CommentUpdateForm
    template_name = "common/form.html"

    def get_success_url(self):
        return reverse("memories:detail", kwargs={"pk": self.object.memory_id})

    def test_func(self):
        return self.get_object().author == self.request.user or self.request.user.has_perm("memories.change_comment")


class DeleteComment(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Comment
    template_name = "common/delete_form.html"

    def get_success_url(self):
        return reverse("memories:detail", kwargs={"pk": self.object.memory_id})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CommentDeleteForm(instance=self.object)
        return context

    def test_func(self):
        return self.get_object().author == self.request.user or self.request.user.has_perm("memories.delete_comment")
