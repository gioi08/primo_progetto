from django.contrib import admin
from django.urls import path
from news.views import home,articoloDetailView,listaArticoli,queryBase,giornalistaDetailView,index_news

app_name="news"
urlpatterns=[
path("homepage/",home,name="home"),
path("articoli/<int:pk>",articoloDetailView, name="articolo_detail"),
path("lista_articoli_giornalista/",listaArticoli,name="lista_articoli_giornalista"),
path("lista_articoli/",listaArticoli,name="lista_articoli"),
path("lista_articoli/<int:pk>",listaArticoli,name="lista_articoli_giornalisti"),
path("query_base/",queryBase,name="query_base"),
path("giornalista_detail/<int:pk>/",giornalistaDetailView,name="giornalista_detail"),
path("index_news/",index_news,name="index_news")
]