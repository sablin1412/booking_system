from django.db import models
from projects.models import Project


class StageQuerySet(models.QuerySet):
    """Пользовательский QuerySet для этапов."""

    def active(self):
        return self.filter(status=Stage.Status.IN_PROGRESS)

    def completed(self):
        return self.filter(status=Stage.Status.COMPLETED)

    def for_project(self, project_id):
        return self.filter(project_id=project_id)


class StageManager(models.Manager.from_queryset(StageQuerySet)):
    """Пользовательский менеджер модели Stage."""

    pass


class Stage(models.Model):
    class Status(models.TextChoices):
        IN_PROGRESS = "В работе", "В работе"
        COMPLETED = "Завершено", "Завершено"
        CANCELLED = "Отменено", "Отменено"

    project = models.ForeignKey(
        Project,
        on_delete=models.PROTECT,
        related_name="stages",
        verbose_name="Проект",
    )
    stage_name = models.CharField(
        max_length=200,
        verbose_name="Название этапа",
        help_text="Краткое название этапа работы.",
    )
    status = models.CharField(
        max_length=50,
        choices=Status.choices,
        default=Status.IN_PROGRESS,
        verbose_name="Статус",
        help_text="Текущее состояние выполнения этапа.",
    )

    objects = StageManager()

    def mark_completed(self):
        self.status = self.Status.COMPLETED
        self.save(update_fields=["status"])

    def __str__(self):
        return f"{self.project} — {self.stage_name}"

    class Meta:
        ordering = ["pk"]
        verbose_name = "Этап"
        verbose_name_plural = "Этапы"