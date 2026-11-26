from django.contrib import admin
from django.db.models import Count, Q
from projects.models import Project
from stages.models import Stage


class StageInline(admin.TabularInline):
    model = Stage
    fields = ("stage_name", "status")
    extra = 0
    can_delete = False


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "student",
        "supervisor",
        "active_stages_count",
    )
    list_display_links = ("title",)
    search_fields = ("title", "student", "supervisor")
    list_filter = ("supervisor",)
    ordering = ("title",)
    list_per_page = 20
    readonly_fields = ("id",)
    inlines = (StageInline,)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(
            active_stages=Count(
                "stages",
                filter=Q(stages__status=Stage.Status.IN_PROGRESS),
            )
        )

    @admin.display(
        description="Активных этапов",
        ordering="active_stages",
    )
    def active_stages_count(self, obj):
        return obj.active_stages