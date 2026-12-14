from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.test import TestCase
from django.urls import reverse

from .models import Client, Emprunt, Livre


class BibliothequeTests(TestCase):
    def setUp(self):
        # Données de départ, recréées avant chaque test
        User.objects.create_user("responsable", password="mdp-de-test-123")
        self.livre = Livre.objects.create(titre="Test", auteur="Auteur", exemplaires=3)
        self.lecteur = Client.objects.create(
            nom="Dupont", prenom="Alice", email="alice@example.com"
        )

    def test_dashboard_exige_une_connexion(self):
        reponse = self.client.get(reverse("dashboard"))
        self.assertEqual(reponse.status_code, 302)  # redirection vers la connexion

    def test_dashboard_compte_les_livres_sortis(self):
        Emprunt.objects.create(livre=self.livre, client=self.lecteur)
        self.client.login(username="responsable", password="mdp-de-test-123")
        reponse = self.client.get(reverse("dashboard"))
        self.assertEqual(reponse.context["total_sortis"], 1)
        self.assertEqual(reponse.context["total_disponibles"], 2)

    def test_email_client_unique(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Client.objects.create(nom="Autre", prenom="Bob", email="alice@example.com")

    def test_livre_emprunte_ne_peut_pas_etre_supprime(self):
        Emprunt.objects.create(livre=self.livre, client=self.lecteur)
        with self.assertRaises(ProtectedError):
            self.livre.delete()