from django.db import models

class Language(models.Model):

    name = models.CharField(max_length=100)

    creator = models.CharField(max_length=100)

    year = models.IntegerField()

    description = models.TextField()

    image = models.URLField()

    def __str__(self):
        return self.name