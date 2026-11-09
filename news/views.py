from django.shortcuts import render
from django.http import HttpResponse

from .models import Articolo, Giornalista

# Create your views here.
#def home(request):
#    return HttpResponse("<h1>Homepage!</h1>")

#def home(request):
#    a=[]
#    g=[]
#    for art in Articolo.objects.all():
#        a.append(art.titolo)
#
#    for gio in Giornalista.objects.all():
#        g.append(gio.nome)
#
#    response=str(a)+"<br>" + str(g)
#    print(response)
#
#    return HttpResponse("<h1>"+response+"</h1>")

def home(request):
    a=""
    g=""
    for art in Articolo.objects.all():
        a+=(art.titolo+"<br>")

    for gio in Giornalista.objects.all():
        g+=(gio.nome+"<br>")

    response="Articoli:<br>" + a +"<br>Giornalisti:<br>"+g
    return HttpResponse("<h1>"+response+"</h1>")

def articoloDetailView(request,pk):
    #articolo=Articolo.objects.get(pk=pk)
    articolo=get_object_or_404(Articolo,pk=pk)
    context={"articolo":articolo}
    return render(request,"articolo_detail.html",context)

def listaArticoli(request,pk=None):
    if pk==None:
        articoli=Articolo.objects.all(giornalista_id=pk)
    else:
        articoli=Articolo.objects.filter(giornalista_id=pk)
    context={
        'articoli':articoli
    }
    return render(request, 'lista_articoli.html',context)

def queryBase(request):
    #1. Tutti gli articoli scritti da giornalisti di un certo cognome
    articoli_cognome=Articolo.objects.filter(giornalista__cognome='Rossi')
    #2. Totale
    numero_totale_articoli=Articolo.objects.count()

    #3. Contare il numero di articoli scritti da un giornalista specifico:
    giornalista_1=Giornalista.objects.get(id=1)
    numero_articoli_giornalista_1=Articolo.objects.filter(visualizzazioni=0)

    #4. ordinare gli articoli per numero di visualizzazioni in ordine decrescente:
    articoli_ordinati=Articolo.objects.order_by('-visualizzazioni')

    #5. tutti gli articoli che non hanno visualizzazioni
    articoli_senza_visualizzazioni=Articolo.objects.filter(visualizzazioni=0)

    #6. articolo più visualizzato
    articolo_piu_visualizzato=Articolo.object.order_by('-visualizzazioni').first()

