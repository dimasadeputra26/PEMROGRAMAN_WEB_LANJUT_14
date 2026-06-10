from django.db import models


class Anime(models.Model):
    judul = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    tahun = models.IntegerField()

    def __str__(self):
        return self.judul