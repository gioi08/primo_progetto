from django.contrib import admin
from django.urls import path
from forms_app.views import contatti,lista_contatti, modifica_contatto,elimina_contatto

app_name="forms_app"
urlpatterns = [
    path('contattaci/',contatti,name='contatti'),
    path('lista_contatti/',lista_contatti, name='lista contatti'),
    path('modifica_contatto',modifica_contatto, name="modifica contatti"),
    path('elimina_contatto',elimina_contatto,name="elimina contatto")
]
