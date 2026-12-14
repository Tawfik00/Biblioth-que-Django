# Bibliothèque : tableau de bord Django

Application web Django qui aide le bibliothécaire à suivre les livres
(disponibles, sortis, commandés), les clients et les emprunts.

## Fonctionnalités

- Tableau de bord : livres disponibles, livres sortis, livres commandés
- Gestion des livres, des clients, des emprunts et des commandes
  via l'interface d'administration de Django
- Accès au tableau de bord réservé aux utilisateurs connectés
- Tests unitaires

## Prérequis

- Python 3.10 ou plus
- Git

## Installation (Windows, Git Bash)

```bash
git clone https://github.com/Tawfik00/Biblioth-que-Django.git
cd Biblioth-que-Django
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
Créer à la racine un fichier `.env` contenant une clé secrète :
    SECRET_KEY=une-longue-chaine-aleatoire
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Dans PowerShell, l'activation se fait avec `.venv\Scripts\activate`.

## Utilisation

1. Ouvrir http://127.0.0.1:8000/ et se connecter avec le compte créé.
2. Ajouter des livres, des clients, des emprunts et des commandes
   dans l'administration : http://127.0.0.1:8000/admin/
3. Consulter le tableau de bord pour voir l'état de la bibliothèque.

Si le port 8000 est occupé, lancer le serveur sur un autre port,
par exemple `python manage.py runserver 8002`.

## Tests

```bash
python manage.py test
```

## Limites connues

- Pas de date de retour prévue : les retards ne sont pas détectés.
- Le stock n'est pas mis à jour automatiquement à la réception d'une commande.
- Les emprunts et les commandes s'encodent dans l'administration.
- Réglages de développement uniquement (`DEBUG` activé).

## Technologies

Python, Django 5.2, SQLite, Bootstrap 5.