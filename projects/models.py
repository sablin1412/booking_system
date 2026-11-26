from django.db import models


class Project(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="Название проекта",
        help_text="Укажите полное название учебного проекта.",
    )
    student = models.CharField(
        max_length=200,
        verbose_name="Студент",
        help_text="ФИО студента, выполняющего проект.",
    )
    supervisor = models.CharField(
        max_length=200,
        verbose_name="Руководитель",
        help_text="ФИО научного руководителя.",
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["title"]
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"