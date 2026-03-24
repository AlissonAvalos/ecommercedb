"""
URL configuration for ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from django.contrib.auth import views as auth_views
from tienda import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    #autenticacion 
    path('post_login/', views.post_login, name='post_login'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    #registro
      path('registro/', views.registro_cliente, name='registro_cliente'),
    path('registro_admin/', views.registro_admin, name='registro_admin'),  # solo superuser
    # Perfil cliente
    path('perfil/', views.perfil, name='perfil'),
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
    path('perfil/eliminar/', views.eliminar_perfil, name='eliminar_perfil'),
    # Dashboard administrador
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/clientes/', views.listar_clientes, name='listar_clientes'),
    # Categorías
    path('categorias/', views.listar_categorias, name='listar_categorias'),
    path('categorias/nueva/', views.crear_categoria, name='crear_categoria'),
    path('categorias/<int:pk>/editar/', views.editar_categoria, name='editar_categoria'),
    path('categorias/<int:pk>/eliminar/', views.eliminar_categoria, name='eliminar_categoria'),
    # Productos
    path('productos/', views.listar_productos, name='listar_productos'),
    path('productos/nuevo/', views.crear_producto, name='crear_producto'),
    path('productos/<int:pk>/editar/', views.editar_producto, name='editar_producto'),
    path('productos/<int:pk>/eliminar/', views.eliminar_producto, name='eliminar_producto'),
    path('productos/<str:pk>/reactivar/', views.reactivar_producto, name='reactivar_producto'),

    
    # Stock
    path('stock/', views.listar_stock, name='listar_stock'),
    path('stock/nuevo/', views.crear_stock, name='crear_stock'),
    path('stock/<int:pk>/editar/', views.editar_stock, name='editar_stock'),
    path('stock/<int:pk>/eliminar/', views.eliminar_stock, name='eliminar_stock'),

    #ver productos y detalle 
    path('ver_productos/', views.productos_por_categoria, name='ver_productos'),
    path('ver_productos/<int:pk>/', views.detalle_producto, name='detalle_producto'),

      # Carrito

    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('carrito/agregar/<str:codigo>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('carrito/<str:codigo>/<str:accion>/', views.actualizar_carrito, name='actualizar_carrito'),

    # Pedidos cliente
    path('mis_pedidos/', views.mis_pedidos, name='mis_pedidos'),
    
    # Pedidos administrador
    path('pedidos/', views.listar_pedidos, name='listar_pedidos'),
     path('realizar_pedido/', views.realizar_pedido, name='realizar_pedido'),
    #buscar producto
    path('buscar/', views.buscar_productos, name='buscar_productos'),
]

# permite servir archivos de MEDIA en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
