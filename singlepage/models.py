from django.db import models

class Texts(models.Model):
    text = models.CharField(max_length=64)

    def __str__(self):
        return self.text
