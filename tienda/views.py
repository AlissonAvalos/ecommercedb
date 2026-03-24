from django.contrib import messages
from django.db import IntegrityError, connection
from django.utils import timezone
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404 
from .models import Categoria, DetallePedido, Pedido, Producto, Stock, Usuario
from .forms import CategoriaForm, ProductoForm, StockForm, RegistroClienteForm, RegistroAdminForm, PerfilForm
from django.contrib.auth.decorators import login_required, user_passes_test


#roles 
def es_superuser(user):
    return user.is_superuser

def es_admin(user):
    return user.rol == 'admin'

def es_cliente(user):
    return user.rol == 'cliente'
#categoria 
@user_passes_test(es_admin)
def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(listar_categorias)
    else:
         form = CategoriaForm()
    return render(request, 'categorias_form.html', {'form': form})
    #return HttpResponse('crear categoria')
@user_passes_test(es_admin)
def eliminar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    categoria.delete()
    return redirect('listar_categorias')
    
@user_passes_test(es_admin)
def listar_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'categoria.html', {'categorias': categorias})
   
@user_passes_test(es_admin)
def editar_categoria(request, pk):
   categoria = get_object_or_404(Categoria, pk=pk)
   if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('listar_categorias')
   else:
        form = CategoriaForm(instance=categoria)
   return render(request, 'categorias_form.html', {'form': form})
    #return HttpResponse('editar categoria')

#producto
@user_passes_test(es_admin)
def listar_productos(request):
    activos = Producto.objects.filter(estado='activo')
    inactivos = Producto.objects.filter(estado='inactivo')
    eliminados = Producto.objects.filter(estado='eliminado')
    return render(request, 'producto.html', {
        'activos': activos,
        'inactivos': inactivos,
        'eliminados': eliminados
    })

@user_passes_test(es_admin)
def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('listar_productos')
    else:
        form = ProductoForm()
    return render(request, 'productos_form.html', {'form': form})

@user_passes_test(es_admin)
def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('listar_productos')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'productos_form.html', {'form': form})


def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    producto.estado = 'eliminado'   # marcar como eliminado
    producto.save()
    messages.success(request, "Producto eliminado correctamente.")
    return redirect('listar_productos')

@user_passes_test(es_admin)
def reactivar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    producto.estado = 'activo'
    producto.save()
    return redirect('listar_productos')

#stock
@user_passes_test(es_admin)
def listar_stock(request):
    stock = Stock.objects.all()
    return render(request, 'stock.html', {'stock': stock})

@user_passes_test(es_admin)
def crear_stock(request):
    if request.method == 'POST':
        form = StockForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_stock')
    else:
        form = StockForm()
    return render(request, 'stock_form.html', {'form': form})

@user_passes_test(es_admin)
def editar_stock(request, pk):
    stock = get_object_or_404(Stock, pk=pk)
    if request.method == 'POST':
        form = StockForm(request.POST, instance=stock)
        if form.is_valid():
            form.save()
            return redirect('listar_stock')
    else:
        form = StockForm(instance=stock)
    return render(request, 'stock_form.html', {'form': form})

@user_passes_test(es_admin)
def eliminar_stock(request, pk):
    stock = get_object_or_404(Stock, pk=pk)
    stock.delete()
    return redirect('listar_stock')

#para ver productos 
def productos_por_categoria(request):
    categorias = Categoria.objects.all().prefetch_related('producto_set')
    return render(request, 'ver_productos.html', {'categorias': categorias})

def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    return render(request, 'detalle_producto.html', {'producto': producto})

#para diferenciar  los roles 
@login_required
def post_login(request):
    if request.user.rol == 'admin':
        return redirect('admin_dashboard')
    else:
        return redirect('home')


# --- Registro ---
def registro_cliente(request):
    if request.method == 'POST':
        form = RegistroClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistroClienteForm()
    return render(request, 'registration/registro_cliente.html', {'form': form})

@user_passes_test(es_superuser)
def registro_admin(request):
    if request.method == 'POST':
        form = RegistroAdminForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistroAdminForm()
    return render(request, 'registration/registro_admin.html', {'form': form})

# --- Perfil Cliente ---

@login_required
def mis_pedidos(request):
    # Traemos todos los pedidos del usuario ordenados por fecha descendente
    pedidos = Pedido.objects.filter(cliente=request.user).order_by('-fecha')
    return render(request, 'mis_pedidos.html', {
        'pedidos': pedidos
    })

@login_required
@user_passes_test(es_cliente)
def perfil(request):
    return render(request, 'registration/perfil.html', {'usuario': request.user})

@login_required
@user_passes_test(es_cliente)
def editar_perfil(request):
    usuario = request.user
    if request.method == 'POST':
        form = PerfilForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            return redirect('perfil')
    else:
        form = PerfilForm(instance=usuario)
    return render(request, 'registration/perfil_form.html', {'form': form})

@login_required
@user_passes_test(es_cliente)
def eliminar_perfil(request):
    usuario = request.user
    if request.method == 'POST':
        usuario.delete()
        return redirect('home')
    return render(request, 'registration/perfil_confirm_delete.html', {'usuario': usuario})

#admin
@user_passes_test(es_admin)
def admin_dashboard(request):
    clientes = Usuario.objects.filter(rol='cliente')
    return render(request, 'crud_administrador.html', {'clientes': clientes})

@user_passes_test(es_admin)
def listar_clientes(request):
    clientes = Usuario.objects.filter(rol='cliente')
    return render(request, 'clientes.html', {'clientes': clientes})

#gestionar carro
def agregar_al_carrito(request, codigo):
    producto = Producto.objects.get(codigo=codigo)
    carrito = request.session.get('carrito', {})

    # Descontar stock
    if producto.stock.cantidad > 0:
        producto.stock.cantidad -= 1
        producto.save()
        carrito[str(producto.codigo)] = carrito.get(str(producto.pk), 0) + 1
        request.session['carrito'] = carrito
        request.session.modified = True
    return redirect('ver_carrito')
def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    productos = []
    total_compra = 0

    for codigo, cantidad in carrito.items():
        producto = Producto.objects.get(codigo=codigo)  
        subtotal = producto.precio * cantidad
        total_compra += subtotal
        productos.append({
            'producto': producto,
            'cantidad': cantidad,
            'subtotal': subtotal
        })

    return render(request, 'carrito.html', {
        'productos': productos,
        'total_compra': total_compra
    })


def actualizar_carrito(request, codigo=None, accion=None):
    carrito = request.session.get('carrito', {})

    if accion == 'vaciar':
        for cod, cantidad in carrito.items():
            producto = Producto.objects.get(codigo=cod)
            producto.stock.cantidad += cantidad
            producto.stock.save()
        carrito = {}
    elif codigo in carrito:
        producto = Producto.objects.get(codigo=codigo)
        if accion == 'aumentar' and producto.stock.cantidad > 0:
            carrito[codigo] += 1
            producto.stock.cantidad -= 1
            producto.stock.save()
        elif accion == 'disminuir':
            carrito[codigo] -= 1
            producto.stock.cantidad += 1
            producto.stock.save()
            if carrito[codigo] <= 0:
                del carrito[codigo]
        elif accion == 'eliminar':
            cantidad = carrito[codigo]
            producto.stock.cantidad += cantidad
            producto.stock.save()
            del carrito[codigo]

    request.session['carrito'] = carrito
    return redirect('ver_carrito')


#pedido

@login_required
@login_required
def realizar_pedido(request):
    carrito = request.session.get('carrito', {})
    if not carrito:
        return redirect('ver_productos')

    productos = []
    total_compra = 0
    for codigo, cantidad in carrito.items():
        producto = Producto.objects.get(codigo=codigo)
        subtotal = producto.precio * cantidad
        productos.append({
            "producto": producto,
            "cantidad": cantidad,
            "subtotal": subtotal
        })
        total_compra += subtotal

    if request.method == 'POST':
        metodo_pago = request.POST.get('metodo_pago')

        # Validar stock de todo el carrito antes de crear el pedido
        errores = []
        for item in productos:
            stock = item["producto"].stock
            if stock.cantidad < item["cantidad"]:
               errores.append(
        f"No hay suficiente stock para {item['producto'].nombre}. "
        f"Disponibles: {stock.cantidad}, solicitados: {item['cantidad']}.")

        if errores:
            for e in errores:
                messages.error(request, e)
            return redirect('ver_carrito')

        # Si todo tiene stock suficiente, recién se crea el pedido
        pedido = Pedido.objects.create(
            cliente=request.user,
            fecha=timezone.now(),
            estado='pendiente',
            metodo_pago=metodo_pago
        )

        # Insertar detalles y descontar stock
        for item in productos:
            DetallePedido.objects.create(
                pedido=pedido,
                producto_codigo=item["producto"],
                cantidad=item["cantidad"],
                precio_unitario=item["producto"].precio,
                precio=item["subtotal"],
                subtotal=item["subtotal"]
            )

            stock = item["producto"].stock
            stock.cantidad -= item["cantidad"]
            stock.save()

        # Vaciar carrito
        request.session['carrito'] = {}

        return render(request, 'confirmacion.html', {
            'pedido': pedido,
            'productos': productos,
            'total_compra': total_compra
        })

    return render(request, 'realizar_pedidos.html', {
        "productos": productos,
        "total_compra": total_compra
    })

#para que el administrador vea los pedidos asociados a un  cliente
# Solo admins
@user_passes_test(lambda u: u.is_staff or u.rol == 'admin')
def listar_pedidos(request):
    if request.method == 'POST':
        pedido_id = request.POST.get('pedido_id')
        nuevo_estado = request.POST.get('estado')
        pedido = get_object_or_404(Pedido, id=pedido_id)
        pedido.estado = nuevo_estado
        pedido.save()
        return redirect('listar_pedidos')

    pedidos = Pedido.objects.select_related('cliente').all()
    return render(request, 'listar_pedidos.html', {'pedidos': pedidos})

#para buscar un producto por nombre o categoria 
def buscar_productos(request):
    query = request.GET.get('q')
    productos = Producto.objects.all()
    if query:
        productos = productos.filter(nombre__icontains=query) | productos.filter(categoria__nombre__icontains=query)
    return render(request, 'buscar.html', {'productos': productos})

# Create your views here.
