from django.urls import path
from . import views

urlpatterns = [
    # Autenticación
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # URLs de Clientes
    path('clientes/', views.lista_clientes, name='lista_clientes'),
    path('clientes/registrar/', views.registrar_cliente, name='registrar_cliente'),
    path('clientes/editar/<int:cliente_id>/', views.editar_cliente, name='editar_cliente'),
    path('clientes/eliminar/<int:cliente_id>/', views.eliminar_cliente, name='eliminar_cliente'),

    # URLs de Productos
    path('productos/', views.lista_productos, name='lista_productos'),
    path('productos/bajo-minimo/', views.productos_bajo_minimo, name='productos_bajo_minimo'),
    path('productos/registrar/', views.registrar_producto, name='registrar_producto'),
    path('productos/editar/<int:producto_id>/', views.editar_producto, name='editar_producto'),
    path('productos/eliminar/<int:producto_id>/', views.eliminar_producto, name='eliminar_producto'),

    # URLs de Servicios Base (Catálogo)
    path('servicios-base/', views.lista_servicios_base, name='lista_servicios_base'),
    path('servicios-base/registrar/', views.registrar_servicio_base, name='registrar_servicio_base'),
    path('servicios-base/editar/<int:servicio_base_id>/', views.editar_servicio_base, name='editar_servicio_base'),
    path('servicios-base/eliminar/<int:servicio_base_id>/', views.eliminar_servicio_base, name='eliminar_servicio_base'),

    # URLs de Servicios
    path('servicios/', views.lista_servicios, name='lista_servicios'),
    path('servicios/registrar/', views.registrar_servicio, name='registrar_servicio'),
    path('servicios/<int:servicio_id>/', views.detalle_servicio, name='detalle_servicio'),
    path('servicios/eliminar/<int:servicio_id>/', views.eliminar_servicio, name='eliminar_servicio'),

    # URLs de Colaboradores
    path('colaboradores/', views.lista_colaboradores, name='lista_colaboradores'),

    # URLs de Proveedores
    path('proveedores/', views.lista_proveedores, name='lista_proveedores'),
]
