from django.contrib import admin
from django.urls import path

from news.views import home,articoloDetailView

urlpatterns=[
path('admin/', admin.site.urls),
path("", home, name="homeview"),
path("articoli/<int:pk>",articoloDetailView, name="articolo_detail")

]