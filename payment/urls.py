# payment/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # L'URL racine de notre application affichera le formulaire de paiement
    path('', views.payment_view, name='payment'),
    # L'URL /success/ affichera la page de confirmation
    path('success/', views.success_view, name='success'),
]