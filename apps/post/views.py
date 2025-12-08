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

class ActualizarPost(UpdateView):
    model = Post
    fields = ['titulo','categoria','descripcion','image']
    template_name ='post/agregar_post.html'
    success_url =reverse_lazy('index')

class EliminarPost(DeleteView):
    model = Post
    template_name ='post/confirma_eliminar.html'
    success_url =reverse_lazy('index')

class ListarPost(ListView):
    model = Post
    template_name ='post/listar_post.html'
    context_object_name = 'posts'
    paginate_by = 3

    def get_context_data(self):
        context= super().get_context_data()
        categorias = Categorias.objects.all()
        context['categorias'] = categorias
        return context

    def get_queryset(self):
        query = self.request.GET.get('buscador')
        queryset = super().get_queryset()

        if query:
            queryset.filter(titulo__icontains = query)
        return queryset.order_by('titulo')


def listar_post_por_categoria(request, categoria):
    categoria_filtrada = Categorias.objects.filter(nombre = categoria)
    post = Post.objects.filter(categoria = categoria_filtrada[0].id).order_by('fecha_agregado')
    categorias = Categorias.objects.all()
    template_name = "post/listar_post.html"
    context = {
        'post' : post,
        'categorias' : categorias
    }
    return render(request,template_name,context)

def ordenar_por(request):
    orden = request.GET.get('orden','')

    if orden == 'fecha':
        post = Post.objects.order_by('fecha_agregado')
    elif orden == 'titulo':
        post = Post.objects.order_by('titulo')
    else:
        post = Post.objects.all()

    context = {
        'post': post
    }
    template_name = "post/listar_post.html"
    return render (render, template_name, context)


#def leer_post(request, id):