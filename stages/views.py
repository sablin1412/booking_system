from django.core.paginator import Paginator
from django.db.models import Count, F, Q
from django.shortcuts import get_object_or_404, render
from projects.models import Project
from stages.models import Stage


def stages_list(request):
    """Список этапов с фильтрацией, сортировкой и пагинацией."""
    project_id = request.GET.get("project", "").strip()
    status = request.GET.get("status", "").strip()
    query = request.GET.get("q", "").strip()
    sort = request.GET.get("sort", "id")

    stages_data = Stage.objects.all()

    if project_id.isdigit():
        stages_data = stages_data.filter(project_id=int(project_id))
    if status:
        stages_data = stages_data.filter(status=status)
    if query:
        stages_data = stages_data.filter(stage_name__icontains=query)

    stages_data = stages_data.annotate(
        project_title=F("project__title"),
    )

    sort_fields = {
        "id": "id",
        "project": "project__title",
        "name": "stage_name",
        "status": "status",
    }
    sort_field = sort_fields.get(sort, "id")
    stages_data = stages_data.order_by(sort_field, "id").values(
        "id",
        "stage_name",
        "status",
        "project_title",
    )

    paginator = Paginator(stages_data, 4)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "stages": page_obj,
        "page_obj": page_obj,
        "projects": Project.objects.order_by("title"),
        "selected_project": project_id,
        "selected_status": status,
        "query": query,
        "sort": sort,
    }
    return render(request, "stages/stages_list.html", context)


def stage_detail(request, stage_id):
    """Карточка этапа с загрузкой проекта через select_related."""
    stage = get_object_or_404(
        Stage.objects.select_related("project"),
        pk=stage_id,
    )
    return render(request, "stages/stage_detail.html", {"stage": stage})


def statistics(request):
    """Статистика этапов по каждому проекту."""
    stats = (
        Project.objects.annotate(
            stages_count=Count("stages"),
            completed_count=Count(
                "stages",
                filter=Q(stages__status="Завершено"),
            ),
        )
        .values("title", "stages_count", "completed_count")
        .order_by("-stages_count", "title")
    )
    total_stages = Stage.objects.count()
    active_stages = Stage.objects.filter(status="В работе").count()
    context = {
        "statistics": stats,
        "total_stages": total_stages,
        "active_stages": active_stages,
    }
    return render(request, "stages/statistics.html", context)