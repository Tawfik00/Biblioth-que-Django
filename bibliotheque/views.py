from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Commande, Emprunt, Livre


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


@login_required
@require_POST
def retour(request, pk):
    emprunt = get_object_or_404(Emprunt, pk=pk, date_retour__isnull=True)
    emprunt.date_retour = timezone.localdate()
    emprunt.save()
    return redirect("dashboard")