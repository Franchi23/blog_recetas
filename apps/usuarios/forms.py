from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from .models import Usuarios

class RegistroUsuarioForm(UserCreationForm):
    class Mesta:
        model = Usuarios
        fields =[ 'nombre', 'apellido', 'mail', 'fecha_nacimiento', 'username','password1','password2' ]

        @transaction.atomic
        def save(self):
            user = super().save(commit = False)
            user.is_superuser = False
            user.is_sataff = False
            user.saver()
            return user
