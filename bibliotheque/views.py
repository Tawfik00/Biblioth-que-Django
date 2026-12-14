from django.db.models import Sum
from django.shortcuts import render

from .models import Emprunt, Livre


def dashboard(request):
    sortis = Emprunt.objects.filter(date_retour__isnull=True)
    total = Livre.objects.aggregate(somme=Sum("exemplaires"))["somme"] or 0

    contexte = {
        "total_disponibles": total - sortis.count(),
        "total_sortis": sortis.count(),
        "sortis": sortis,
    }
    return render(request, "bibliotheque/dashboard.html", contexte)