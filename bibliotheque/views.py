from django.db.models import Sum
from django.shortcuts import render
from .models import Commande, Emprunt, Livre
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    sortis = Emprunt.objects.filter(date_retour__isnull=True)
    commandes = Commande.objects.filter(date_reception__isnull=True)
    total = Livre.objects.aggregate(somme=Sum("exemplaires"))["somme"] or 0

    contexte = {
        "total_disponibles": total - sortis.count(),
        "total_sortis": sortis.count(),
        "sortis": sortis,
        "commandes": commandes,
        "total_commandes": commandes.aggregate(somme=Sum("quantite"))["somme"] or 0,
    }
    return render(request, "bibliotheque/dashboard.html", contexte)