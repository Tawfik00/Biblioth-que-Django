from django.db import models
from django.utils import timezone


class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=150)
    isbn = models.CharField("ISBN", max_length=17, blank=True)
    exemplaires = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.titre

class Client(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField("prénom", max_length=100)
    email = models.EmailField("e-mail", unique=True)
    telephone = models.CharField("téléphone", max_length=30, blank=True)
    adresse = models.CharField(max_length=255, blank=True)
    date_naissance = models.DateField("date de naissance", blank=True, null=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class Emprunt(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.PROTECT)
    client = models.ForeignKey(Client, on_delete=models.PROTECT)
    date_emprunt = models.DateField("date d'emprunt", default=timezone.localdate)
    date_retour = models.DateField("date de retour", blank=True, null=True)

    def __str__(self):
        return f"{self.livre} → {self.client}"


class Commande(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.PROTECT)
    quantite = models.PositiveIntegerField("quantité", default=1)
    date_commande = models.DateField("date de commande", default=timezone.localdate)
    date_reception = models.DateField("date de réception", blank=True, null=True)

    def __str__(self):
        return f"{self.quantite} x {self.livre}"