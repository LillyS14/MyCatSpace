import asyncio

from django.db.models import Avg, Q
from django.views.generic import TemplateView

from cats.models import Cat
from experiences.models import Experience
from memories.models import Memory


async def to_list(queryset):
    return [obj async for obj in queryset]


class Home(TemplateView):
    template_name = "common/home.html"

    async def get(self, request, *args, **kwargs):
        context = self.get_context_data(**kwargs)

        featured_memories = Memory.objects.select_related("author__profile").filter(
            Q(rating__gte=8) | Q(rating__isnull=True))[:2]

        featured_experiences = Experience.objects.select_related("teammate").annotate(
            avg_rating=Avg("memories__rating")).filter(
            Q(avg_rating__gte=8) | Q(avg_rating__isnull=True),
            is_available=True).order_by("-updated_at")[:2]

        first_cat, recent_top_memories, latest_top_experiences = await asyncio.gather(
            Cat.objects.afirst(),
            to_list(featured_memories),
            to_list(featured_experiences),
        )

        context["first_cat"] = first_cat
        context["recent_top_memories"] = recent_top_memories
        context["latest_top_experiences"] = latest_top_experiences

        return self.render_to_response(context)


class Contact(TemplateView):
    template_name = "common/contact.html"
