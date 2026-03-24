from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Categoria, Producto, Stock, Usuario


#categoria 
class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria 
        fields = ['nombre'] 

#producto 
class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['codigo', 'nombre', 'descripcion', 'precio', 'categoria', 'imagen']


#stock
class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = ['producto_codigo', 'cantidad']

#usuario
class RegistroClienteForm(UserCreationForm):
    telefono = forms.CharField(
        max_length=12,
        validators=[Usuario.telefono_regex],
        label="Teléfono",
        help_text="",
        widget=forms.TextInput(attrs={
            "placeholder": "Ej: 912345678",
            "data-bs-toggle": "tooltip",
            "title": "Ingresa tu número de teléfono sin espacios ni guiones"
        })
    )
    direccion = forms.CharField(
        max_length=255,
        label="Dirección",
        help_text="",
        widget=forms.Textarea(attrs={
            "rows": 2,
            "placeholder": "Ej: Calle 123, Comuna",
            "data-bs-toggle": "tooltip",
            "title": "Escribe tu dirección completa, incluyendo calle y comuna"
        })
    )

    class Meta:
        model = Usuario
        fields = ['username', 'email', 'telefono', 'direccion', 'password1', 'password2']
        labels = {
            'username': 'Nombre de usuario',
            'email': 'Correo electrónico',
            'password1': 'Contraseña',
            'password2': 'Confirmar contraseña',
        }
        help_texts = {
        'username': '',   # elimina el help_text por defecto
        'password1': '',  # si quieres ocultar también las reglas largas
        'password2': '',
    }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Eliminar los help_text que Django pone por defecto
        self.fields['username'].help_text = ""
        self.fields['password1'].help_text = ""
        self.fields['password2'].help_text = ""

        # Agregar tooltips en español
        self.fields['password1'].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Ingresa tu contraseña",
            "data-bs-toggle": "tooltip",
            "title": "Debe tener al menos 8 caracteres"
        })
        self.fields['password2'].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Confirma tu contraseña",
            "data-bs-toggle": "tooltip",
            "title": "Repite la contraseña para confirmarla"
        })

    def clean_username(self):
        # Desactiva la validación de unicidad para que el username se repita 
        return self.cleaned_data.get('username')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.rol = 'cliente'
        if commit:
            user.save()
        return user

class RegistroAdminForm(UserCreationForm):
    telefono = forms.CharField(
        max_length=12,
        validators=[Usuario.telefono_regex],
        label="Teléfono",
        help_text="",
        widget=forms.TextInput(attrs={
            "placeholder": "Ej: 912345678",
            "data-bs-toggle": "tooltip",
            "title": "Ingresa tu número de teléfono sin espacios ni guiones"
        })
    )
    direccion = forms.CharField(
        max_length=255,
        label="Dirección",
        help_text="",
        widget=forms.Textarea(attrs={
            "rows": 2,
            "placeholder": "Ej: Calle 123, Comuna",
            "data-bs-toggle": "tooltip",
            "title": "Escribe tu dirección completa, incluyendo calle y comuna"
        })
    )

    class Meta:
        model = Usuario
        fields = ['username', 'email', 'telefono', 'direccion', 'password1', 'password2']
        labels = {
            'username': 'Nombre de usuario',
            'email': 'Correo electrónico',
            'password1': 'Contraseña',
            'password2': 'Confirmar contraseña',
        }
        help_texts = {
        'username': '',   # elimina el help_text por defecto
        'password1': '',  # si quieres ocultar también las reglas largas
        'password2': '',
    }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Eliminar los help_text que Django pone por defecto
        self.fields['username'].help_text = ""
        self.fields['password1'].help_text = ""
        self.fields['password2'].help_text = ""

        # Agregar tooltips en español
        self.fields['password1'].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Ingresa tu contraseña",
            "data-bs-toggle": "tooltip",
            "title": "Debe tener al menos 8 caracteres"
        })
        self.fields['password2'].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Confirma tu contraseña",
            "data-bs-toggle": "tooltip",
            "title": "Repite la contraseña para confirmarla"
        })

    def clean_username(self):
        # Desactiva la validación de unicidad para que username se pueda repetir 
        return self.cleaned_data.get('username')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.rol = 'admin'   # asigna automáticamente el rol de administrador
        if commit:
            user.save()
        return user

class PerfilForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['username', 'email', 'telefono', 'direccion']