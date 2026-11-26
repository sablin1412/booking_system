from django.db import models


class Project(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="Название проекта",
    )
    student = models.CharField(
        max_length=200,
        verbose_name="Студент",
    )
    supervisor = models.CharField(
        max_length=200,
        verbose_name="Руководитель",
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["title"]
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"