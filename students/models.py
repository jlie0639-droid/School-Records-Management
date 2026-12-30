
from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    student_class = models.CharField(max_length=20)
    age = models.PositiveIntegerField()

    admission_number = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not self.admission_number:
            self.admission_number = f"STU{self.pk:03d}"
            super().save(update_fields=["admission_number"])

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
