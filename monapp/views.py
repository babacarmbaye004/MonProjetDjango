from django.shortcuts import render

# 1. Vue Accueil
def accueil(request):
    # render veut dire "Prépare l'assiette avec ce fichier HTML"
    return render(request, 'monapp/accueil.html')

# 2. Vue À propos
def a_propos(request):
    return render(request, 'monapp/a_propos.html')

# 3. Vue Contact
def contact(request):
    return render(request, 'monapp/contact.html')