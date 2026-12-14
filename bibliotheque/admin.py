from django.contrib import admin

from .models import Client, Commande, Emprunt, Livre

admin.site.register(Livre)
admin.site.register(Client)
admin.site.register(Emprunt)
admin.site.register(Commande)