from django.db import models


class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=150)
    isbn = models.CharField("ISBN", max_length=17, blank=True)
    exemplaires = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.titre