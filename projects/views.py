from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from projects.models import Project


def projects_list(request):
    """Список проектов с поиском по названию и студенту."""
    query = request.GET.get("q", "").strip()
    projects = Project.objects.order_by("title")
    if query:
        projects = projects.filter(
            Q(title__icontains=query) | Q(student__icontains=query)
        )
    context = {
        "projects": projects,
        "query": query,
    }
    return render(request, "projects/projects_list.html", context)


def project_detail(request, project_id):
    """Карточка проекта и его этапы через обратную связь."""
    project = get_object_or_404(Project, pk=project_id)
    stages = project.stages.exclude(status="Отменено").order_by("pk")
    context = {
        "project": project,
        "stages": stages,
    }
    return render(request, "projects/project_detail.html", context)