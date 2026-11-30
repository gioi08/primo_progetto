from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, "prova_pratica_1_B/index.html")

def massimo(request):
    from random import randint

    numeri = sorted((randint(1, 20) for _ in range(3)), reverse=True)
    context = {
        "var1": numeri[0],
        "var2": numeri[1],
        "var3": numeri[2],
    }
    return render(request, "prova_pratica_1_B/massimo.html", context)

def pari(request):
    from random import randint
    lista = [randint(1, 20) for _ in range(30)]

    contpar = 0
    contdisp = 0
    for numero in lista:
        if numero % 2 == 0:
            contpar += 1
        else:
            contdisp += 1

    context = {
        "lista": lista,
        "contpar": contpar,
        "contdisp": contdisp,
    }
    return render(request, "prova_pratica_1_B/pari.html", context)

def studenti(request):
    studenti = [
        {"nome": "Mario", "cognome": "Rossi", "classe": "3A"},
        {"nome": "Giulia", "cognome": "Bianchi", "classe": "3A"},
        {"nome": "Luca", "cognome": "Verdi", "classe": "3B"},
    ]
    return render(
        request,
        "prova_pratica_1_B/studenti.html",
        {"studenti": studenti},
    )