from django.urls import path
from apps.post.views import AgregarCategoria,AgregarPost

app_name = 'apps.post'

urlpatterns = [
    path('agregar_categoria/',AgregarCategoria.as_view(), name='agregar_categoria'),
    path('agregar_post/',AgregarPost.as_view(), name='agregar_post'),
]