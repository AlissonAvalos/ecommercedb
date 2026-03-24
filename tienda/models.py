# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from django.contrib.auth.models import AbstractUser, User
from django.conf import settings
from django.core.validators import RegexValidator


class Categoria(models.Model):
    codigo = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'categoria'

    def __str__(self):
        return self.nombre
class DetallePedido(models.Model):
    pedido = models.ForeignKey(
        'Pedido',
        on_delete=models.CASCADE,
        related_name='detalles'
    )
    producto_codigo = models.ForeignKey(
        'Producto',
        on_delete=models.DO_NOTHING,   
        db_column='producto_codigo',
        primary_key=True               
    )
    cantidad = models.IntegerField(blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False   
        db_table = 'detalle_pedido'
        unique_together = (("pedido", "producto_codigo"),)
    

    def __str__(self):
        if self.producto:
            return f"Pedido {self.pedido.id} - {self.producto.nombre} x {self.cantidad}"
        return f"Pedido {self.pedido.id} - Producto eliminado x {self.cantidad}"
    

class Pedido(models.Model):
    fecha = models.DateField()
    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, models.SET_NULL, null=True, blank=True)
    estado = models.CharField(
        max_length=20,
        choices=[('pendiente','Pendiente'),('enviado','Enviado'),('recibido','Recibido')],
        default='pendiente'
    )
    metodo_pago = models.CharField(
        max_length=20,
        choices=[('transferencia','Transferencia'),('tarjeta','Tarjeta'),('efectivo','Efectivo')],
        default='transferencia'
    )
    
    class Meta:
        managed = False
        db_table = 'pedido'


class Producto(models.Model):
    ESTADOS = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('eliminado', 'Eliminado'),
    ]

    codigo = models.CharField(primary_key=True, max_length=20)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.ForeignKey(Categoria, models.DO_NOTHING, blank=True, null=True)
    imagen = models.FileField(upload_to='productos/', blank=True, null=True)
    estado = models.CharField(
        max_length=10,
        choices=ESTADOS,
        default='activo'
    )


    class Meta:
        managed = False
        db_table = 'producto'

    def __str__(self):
        return self.nombre 


class Stock(models.Model):
    producto_codigo = models.OneToOneField(
        Producto,
        on_delete=models.CASCADE,   
        db_column='producto_codigo',
        primary_key=True,
        verbose_name="Producto"
    )
    cantidad = models.IntegerField(blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'stock'
    
    def __str__(self):
     return f"{self.producto_codigo.nombre} - {self.cantidad}"

class Usuario(AbstractUser):
    ROLES = (
        ('admin', 'Administrador'),
        ('cliente', 'Cliente'),
    )
    rol = models.CharField(max_length=20, choices=ROLES, default='cliente')
    email = models.EmailField(unique=True)

    telefono_regex = RegexValidator(
        regex=r'^\+?56\d{9}$',
        message="El teléfono debe tener el formato +569XXXXXXXX"
    )
    telefono = models.CharField(validators=[telefono_regex], max_length=12, blank=False)
    direccion = models.CharField(max_length=255)

    # Sobrescribir username para que no sea único
    username = models.CharField(max_length=150, blank=True, null=True, unique=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []  #ya no obligas a username

    class Meta:
        db_table = 'Usuario'
        managed = False
