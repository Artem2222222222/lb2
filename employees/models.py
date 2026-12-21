from django.db import models


class Employee(models.Model):
    """Сотрудник компании — первая сущность предметной области."""

    full_name = models.CharField("ФИО", max_length=200)
    position = models.CharField("должность", max_length=100)
    hired_at = models.DateField("дата приёма")

    class Meta:
        verbose_name = "сотрудник"
        verbose_name_plural = "сотрудники"
        ordering = ["full_name"]

    def __str__(self) -> str:
        return self.full_name
