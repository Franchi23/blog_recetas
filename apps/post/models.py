from django.db import models

# Create your models here.

class Categorias(models.Model):
    nombre = models.CharField(max_length=45,unique=True)

    def __str__(self):
        return self.nombre
    
class Post(models.Model):
    titulo = models.CharField(max_length=100, null= False)
    descripcion = models.TextField()
    image = models.ImageField(null=True,blank=True, upload_to='post', default='post/post_default.png')
    categoria = models.ForeignKey(Categorias, on_delete=models.SET_NULL,null=True)
    fecha_agregado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
