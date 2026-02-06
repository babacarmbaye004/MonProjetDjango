from django.urls import path
from . import views  # Le point '.' signifie "ici même"

urlpatterns = [
    path('', views.accueil, name='accueil'), # '' vide veut dire la racine du site
    path('a-propos/', views.a_propos, name='a_propos'),
    path('contact/', views.contact, name='contact'),
]