from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from tienda.forms import RegistroAdminForm, RegistroClienteForm
from .models import  Categoria, DetallePedido, Producto, Stock,  Pedido, Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    add_form = RegistroAdminForm   #  formulario para crear usuarios en el admin
    form = RegistroClienteForm     #  formulario para editar usuarios
    model = Usuario

    list_display = ('email', 'username', 'rol', 'is_staff', 'is_superuser')
    list_filter = ('rol', 'is_staff', 'is_superuser')
    ordering = ('email',)

    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('rol', 'telefono', 'direccion')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('rol', 'telefono', 'direccion')}),
    )
admin.site.register(Producto)
admin.site.register(Pedido)
#admin.site.register(Rol)
admin.site.register(Categoria)
admin.site.register(Stock)
admin.site.register(DetallePedido)


# Register your models here.
