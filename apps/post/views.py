from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DeleteView

from apps.post.models import Categorias,Post

# Create your views here.
# ------------- CATEGORIAS ---------------
class AgregarCategoria(CreateView):
    model = Categorias
    fields = ['nombre']
    template_name ='post/agregar_categoria.html'
    success_url =reverse_lazy('index')

# ---------------- POST -------------------
class AgregarPost(CreateView):
    model = Post
    fields = ['titulo','categoria','descripcion','image']
    template_name ='post/agregar_post.html'
    success_url =reverse_lazy('index')