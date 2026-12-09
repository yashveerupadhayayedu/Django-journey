from django.db import models

# Create your models here.
class Task(models.Model):
    task = models.CharField(max_length=15)

    def __str__(self):
        return f"Your task is {self.task}."