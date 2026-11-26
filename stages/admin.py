from django.contrib import admin, messages
from stages.models import Stage


@admin.register(Stage)
class StageAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "stage_name",
        "project",
        "project_student",
        "status",
    )
    list_display_links = ("id", "stage_name")
    list_editable = ("status",)
    search_fields = ("stage_name", "project__title", "project__student")
    list_filter = ("status", "project")
    ordering = ("id",)
    list_per_page = 20
    readonly_fields = ("id",)
    list_select_related = ("project",)
    autocomplete_fields = ("project",)
    actions = ("mark_as_completed", "mark_as_in_progress")

    @admin.display(description="Студент", ordering="project__student")
    def project_student(self, obj):
        return obj.project.student

    @admin.action(description="Отметить выбранные как «Завершено»")
    def mark_as_completed(self, request, queryset):
        count = 0
        for stage in queryset:
            stage.mark_completed()
            count += 1
        self.message_user(
            request,
            f"Завершено этапов: {count}.",
            messages.SUCCESS,
        )

    @admin.action(description="Вернуть выбранные «В работу»")
    def mark_as_in_progress(self, request, queryset):
        updated = queryset.update(status=Stage.Status.IN_PROGRESS)
        self.message_user(
            request,
            f"Возвращено в работу: {updated}.",
            messages.SUCCESS,
        )