from django.urls import path
from seconda_app.views import es_if
from seconda_app.views import if_else_elif
from seconda_app.views import es_for
from seconda_app.views import index

app_name="seconda_app"
urlpatterns=[
    path('es_if/',es_if, name='es_if'),
    path("if-else-elif/",if_else_elif,name='if_else_elif'),
    path("es_for/",es_for, name="es_for"),
    path("index",index,name="index")
]