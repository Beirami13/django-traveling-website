from django.db.models import Count
from django.shortcuts import render
from blog.models import Memory


def index(request):
    base = (Memory.objects.filter(visibility="public")
            .select_related("author")
            .prefetch_related("media", "category")
            .annotate(like_count=Count("likes", distinct=True),
                      comment_count=Count("comments", distinct=True)))
    return render(request, "home/index.html", {
        "newest": base.order_by("-created_at")[:4],
        "top": base.order_by("-like_count", "-created_at")[:3],
        "stories": list(base.order_by("-like_count", "-created_at")[:4]),
    })