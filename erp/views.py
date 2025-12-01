from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from datetime import date
from decimal import Decimal

from django.db import models
from .models import Cliente, Producto, Servicio, ServicioBase, ConsumoProducto, Colaborador, Proveedor
from .forms import (ClienteForm, ProductoForm, ServicioBaseForm, ServicioForm,
                    ConsumoProductoForm, ConsumoProductoFormSet, ColaboradorForm, ProveedorForm)


# VISTAS DE AUTENTICACIÓN

def user_login(request):
    """Vista de login personalizada para usuarios del sistema"""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Bienvenido {username}')
                # Redirigir al admin si es staff, sino al dashboard
                if user.is_staff:
                    return redirect('admin:index')
                else:
                    return redirect('dashboard')
            else:
                messages.error(request, 'Usuario o contraseña incorrectos')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    else:
        form = AuthenticationForm()

    return render(request, 'erp/login.html', {'form': form})


def user_logout(request):
    """Vista de logout"""
    logout(request)
    messages.success(request, 'Sesión cerrada exitosamente')
    return redirect('login')


@login_required
def dashboard(request):
    """Dashboard principal para usuarios autenticados"""
    context = {
        'total_clientes': Cliente.objects.count(),
        'total_productos': Producto.objects.count(),
        'total_servicios': Servicio.objects.count(),
        'productos_bajo_stock': Producto.objects.filter(stock_actual__lte=models.F('stock_minimo')).count(),
    }
    return render(request, 'erp/dashboard.html', context)


# VISTAS DE CLIENTES

@login_required
def lista_clientes(request):
    """Muestra la lista de todos los clientes"""
    clientes = Cliente.objects.all().order_by('-id')
    return render(request, 'erp/clientes/lista.html', {'clientes': clientes})


@login_required
def registrar_cliente(request):
    """Formulario para registrar un nuevo cliente"""
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente registrado exitosamente')
            return redirect('lista_clientes')
    else:
        form = ClienteForm()
    return render(request, 'erp/clientes/formulario.html', {'form': form, 'accion': 'Registrar'})


@login_required
def editar_cliente(request, cliente_id):
    """Formulario para editar un cliente existente"""
    cliente = get_object_or_404(Cliente, id=cliente_id)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente actualizado exitosamente')
            return redirect('lista_clientes')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'erp/clientes/formulario.html', {'form': form, 'accion': 'Editar'})


@login_required
def eliminar_cliente(request, cliente_id):
    """Elimina un cliente (requiere confirmación)"""
    cliente = get_object_or_404(Cliente, id=cliente_id)
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, f'Cliente {cliente.nombre} eliminado exitosamente')
        return redirect('lista_clientes')
    return render(request, 'erp/clientes/eliminar.html', {'cliente': cliente})


# VISTAS DE PRODUCTOS

@login_required
def lista_productos(request):
    """Muestra la lista de todos los productos"""
    productos = Producto.objects.all().order_by('nombre')
    return render(request, 'erp/productos/lista.html', {'productos': productos})


@login_required
def productos_bajo_minimo(request):
    """Muestra solo los productos que están bajo el stock mínimo"""
    productos = Producto.objects.all()
    productos_bajos = [p for p in productos if p.bajo_minimo()]
    return render(request, 'erp/productos/bajo_minimo.html', {'productos': productos_bajos})


@login_required
def registrar_producto(request):
    """Formulario para registrar un nuevo producto"""
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto registrado exitosamente')
            return redirect('lista_productos')
    else:
        form = ProductoForm()
    return render(request, 'erp/productos/formulario.html', {'form': form, 'accion': 'Registrar'})


@login_required
def editar_producto(request, producto_id):
    """Formulario para editar un producto existente"""
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            producto = form.save()
            # Verificar si está bajo mínimo después de actualizar
            if producto.bajo_minimo():
                messages.warning(request, f'ALERTA: El producto {producto.nombre} está bajo el stock mínimo')
            else:
                messages.success(request, 'Producto actualizado exitosamente')
            return redirect('lista_productos')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'erp/productos/formulario.html', {'form': form, 'accion': 'Editar'})


@login_required
def eliminar_producto(request, producto_id):
    """Elimina un producto (solo si es administrador)"""
    if not request.user.is_staff:
        messages.error(request, 'No tienes permisos para eliminar productos')
        return redirect('lista_productos')

    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, f'Producto {producto.nombre} eliminado exitosamente')
        return redirect('lista_productos')
    return render(request, 'erp/productos/eliminar.html', {'producto': producto})


# VISTAS DE SERVICIOS BASE (CATÁLOGO)

@login_required
def lista_servicios_base(request):
    """Lista todos los servicios base del catálogo"""
    servicios_base = ServicioBase.objects.all().order_by('nombre')
    return render(request, 'erp/servicios_base/lista.html', {'servicios_base': servicios_base})


@login_required
def registrar_servicio_base(request):
    """Formulario para crear un nuevo servicio base"""
    if request.method == 'POST':
        form = ServicioBaseForm(request.POST)
        if form.is_valid():
            servicio_base = form.save()
            messages.success(request, f'Servicio {servicio_base.nombre} agregado al catálogo')
            return redirect('lista_servicios_base')
    else:
        form = ServicioBaseForm()
    return render(request, 'erp/servicios_base/formulario.html', {'form': form, 'accion': 'Registrar'})


@login_required
def editar_servicio_base(request, servicio_base_id):
    """Formulario para editar un servicio base existente"""
    servicio_base = get_object_or_404(ServicioBase, id=servicio_base_id)
    if request.method == 'POST':
        form = ServicioBaseForm(request.POST, instance=servicio_base)
        if form.is_valid():
            servicio_base = form.save()
            messages.success(request, f'Servicio {servicio_base.nombre} actualizado')
            return redirect('lista_servicios_base')
    else:
        form = ServicioBaseForm(instance=servicio_base)
    return render(request, 'erp/servicios_base/formulario.html', {'form': form, 'accion': 'Editar'})


@login_required
def eliminar_servicio_base(request, servicio_base_id):
    """Elimina un servicio base del catálogo (solo administradores)"""
    if not request.user.is_staff:
        messages.error(request, 'No tienes permisos para eliminar servicios del catálogo')
        return redirect('lista_servicios_base')

    servicio_base = get_object_or_404(ServicioBase, id=servicio_base_id)
    if request.method == 'POST':
        servicio_base.delete()
        messages.success(request, f'Servicio {servicio_base.nombre} eliminado del catálogo')
        return redirect('lista_servicios_base')
    return render(request, 'erp/servicios_base/eliminar.html', {'servicio_base': servicio_base})


# VISTAS DE SERVICIOS

@login_required
def lista_servicios(request):
    """Muestra la lista de todos los servicios registrados"""
    servicios = Servicio.objects.all().order_by('-fecha')
    return render(request, 'erp/servicios/lista.html', {'servicios': servicios})


@login_required
def registrar_servicio(request):
    """Formulario para registrar un nuevo servicio con productos consumidos"""
    if request.method == 'POST':
        form = ServicioForm(request.POST)
        formset = ConsumoProductoFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            servicio = form.save(commit=False)

            # Calcular subtotal de servicios
            subtotal_servicios = sum(sb.precio_base for sb in form.cleaned_data['servicios_base'])

            # Calcular costo de productos consumidos
            costo_productos = Decimal('0')
            for consumo_form in formset:
                if consumo_form.cleaned_data and not consumo_form.cleaned_data.get('DELETE', False):
                    producto = consumo_form.cleaned_data.get('producto')
                    cantidad = consumo_form.cleaned_data.get('cantidad', 0)
                    if producto and cantidad:
                        costo_productos += producto.precio_venta * cantidad

            # Total = subtotal servicios + costo productos + propina (sin descuento primero)
            servicio.total = subtotal_servicios + costo_productos + servicio.propina
            servicio.save()

            # Guardar las relaciones ManyToMany
            form.save_m2m()

            # Guardar productos consumidos
            formset.instance = servicio
            consumos = formset.save()

            # Verificar si es cumpleaños del cliente y aplicar descuento (solo a servicios, NO a productos ni propina)
            if servicio.aplicar_descuento(subtotal_servicios, costo_productos):
                servicio.save()
                messages.success(request, f'¡FELIZ CUMPLEAÑOS {servicio.cliente.nombre}! Se aplicó 20% de descuento en servicios')
            else:
                messages.success(request, 'Servicio registrado exitosamente')

            # Descontar stock de productos consumidos
            servicio.descontar_stock()

            return redirect('lista_servicios')
    else:
        form = ServicioForm()
        formset = ConsumoProductoFormSet()

    # Pasar servicios base y productos con precios para el cálculo dinámico
    servicios_base = ServicioBase.objects.all()
    productos = Producto.objects.filter(stock_actual__gt=0).order_by('nombre')

    return render(request, 'erp/servicios/formulario.html', {
        'form': form,
        'formset': formset,
        'accion': 'Registrar',
        'servicios_base': servicios_base,
        'productos': productos,
    })


@login_required
def detalle_servicio(request, servicio_id):
    """Muestra el detalle de un servicio con los productos consumidos"""
    servicio = get_object_or_404(Servicio, id=servicio_id)
    consumos = ConsumoProducto.objects.filter(servicio=servicio)

    # Calcular subtotal servicios (antes del descuento)
    subtotal_servicios = sum(sb.precio_base for sb in servicio.servicios_base.all())

    # Calcular costo total de productos
    costo_productos = sum(c.costo_total() for c in consumos)

    # Calcular monto del descuento si se aplicó (solo sobre servicios)
    descuento = subtotal_servicios * Decimal('0.20') if servicio.descuento_aplicado else 0

    return render(request, 'erp/servicios/detalle.html', {
        'servicio': servicio,
        'consumos': consumos,
        'subtotal': subtotal_servicios,
        'costo_productos': costo_productos,
        'descuento': descuento,
    })


@login_required
def eliminar_servicio(request, servicio_id):
    """Elimina un servicio (solo si es administrador)"""
    if not request.user.is_staff:
        messages.error(request, 'No tienes permisos para eliminar servicios')
        return redirect('lista_servicios')

    servicio = get_object_or_404(Servicio, id=servicio_id)
    if request.method == 'POST':
        servicio.delete()
        messages.success(request, f'Servicio #{servicio.id} eliminado exitosamente')
        return redirect('lista_servicios')
    return render(request, 'erp/servicios/eliminar.html', {'servicio': servicio})


# VISTA DE INICIO / DASHBOARD

@login_required
def dashboard(request):
    """Página de inicio con resumen del sistema"""
    total_clientes = Cliente.objects.filter(activo=True).count()
    total_productos = Producto.objects.count()
    total_servicios = Servicio.objects.count()

    # Productos bajo mínimo
    productos = Producto.objects.all()
    productos_bajos = [p for p in productos if p.bajo_minimo()]

    # Clientes con cumpleaños hoy
    hoy = date.today()
    clientes_cumple = Cliente.objects.filter(
        fecha_nacimiento__month=hoy.month,
        fecha_nacimiento__day=hoy.day,
        activo=True
    )

    context = {
        'total_clientes': total_clientes,
        'total_productos': total_productos,
        'total_servicios': total_servicios,
        'productos_bajos': productos_bajos,
        'clientes_cumple': clientes_cumple,
    }
    return render(request, 'erp/dashboard.html', context)


# VISTAS DE COLABORADORES

@login_required
def lista_colaboradores(request):
    """Muestra la lista de colaboradores"""
    colaboradores = Colaborador.objects.all().order_by('nombre')
    return render(request, 'erp/colaboradores/lista.html', {'colaboradores': colaboradores})


# VISTAS DE PROVEEDORES

@login_required
def lista_proveedores(request):
    """Muestra la lista de proveedores"""
    proveedores = Proveedor.objects.all().order_by('nombre')
    return render(request, 'erp/proveedores/lista.html', {'proveedores': proveedores})
