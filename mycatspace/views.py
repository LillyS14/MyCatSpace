import asyncio

import httpx
from django.db.models import Avg, Q
from django.views.generic import TemplateView

from cats.models import Cat
from experiences.models import Experience
from memories.models import Memory


CAT_FACT_URL = "https://catfact.ninja/fact?max_length=140"
FALLBACK_CAT_FACT = "Cats typically sleep between 12 and 16 hours a day."


async def get_cat_fact():
    try:
        async with httpx.AsyncClient(timeout=3) as client:
            response = await client.get(CAT_FACT_URL)
            response.raise_for_status()
            return response.json()["fact"]
    except (httpx.HTTPError, KeyError, ValueError, TypeError):
        return FALLBACK_CAT_FACT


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

        first_cat, recent_top_memories, latest_top_experiences, cat_fact = await asyncio.gather(
            Cat.objects.afirst(),
            to_list(featured_memories),
            to_list(featured_experiences),
            get_cat_fact(),
        )

        context["first_cat"] = first_cat
        context["recent_top_memories"] = recent_top_memories
        context["latest_top_experiences"] = latest_top_experiences
        context["cat_fact"] = cat_fact

        return self.render_to_response(context)


class Contact(TemplateView):
    template_name = "common/contact.html"
