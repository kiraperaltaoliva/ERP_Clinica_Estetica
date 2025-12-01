#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para preparar datos de demostración del ERP Clínica Estética
Ejecutar: python scripts/setup_demo.py
"""

import os
import sys
import django
from datetime import date, timedelta
from decimal import Decimal

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

# Configurar Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinica_estetica.settings')
django.setup()

from django.contrib.auth.models import User
from erp.models import (
    Cliente, Producto, ServicioBase, Servicio,
    ConsumoProducto, Colaborador, Proveedor
)

def crear_usuarios():
    """Crear usuarios de prueba"""
    print("📝 Creando usuarios...")

    # Superusuario (Admin)
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@clinica.cl',
            password='admin123',
            first_name='Administrador',
            last_name='Sistema'
        )
        print("  ✅ Superusuario creado: admin / admin123")

    # Recepcionista
    if not User.objects.filter(username='recepcionista').exists():
        User.objects.create_user(
            username='recepcionista',
            email='recepcion@clinica.cl',
            password='recep123',
            first_name='María',
            last_name='González'
        )
        print("  ✅ Recepcionista creada: recepcionista / recep123")

    # Estilista
    if not User.objects.filter(username='estilista').exists():
        User.objects.create_user(
            username='estilista',
            email='estilista@clinica.cl',
            password='estil123',
            first_name='Carlos',
            last_name='Pérez'
        )
        print("  ✅ Estilista creado: estilista / estil123")


def crear_productos():
    """Crear productos de prueba"""
    print("\n📦 Creando productos...")

    productos_data = [
        # Nombre, Precio Venta, Stock Actual, Stock Mínimo
        ('Shampoo Profesional', 7000, 15, 5),
        ('Acondicionador', 6000, 12, 5),
        ('Tinte Castaño', 18000, 3, 5),  # BAJO STOCK
        ('Tinte Rubio', 18000, 2, 5),  # BAJO STOCK
        ('Decolorante', 12000, 8, 3),
        ('Peróxido 20vol', 4500, 20, 8),
        ('Peróxido 30vol', 4500, 18, 8),
        ('Mascarilla Keratina', 15000, 10, 4),
        ('Aceite de Argán', 9000, 14, 6),
        ('Cera Modeladora', 6000, 25, 10),
        ('Spray Fijador', 7500, 22, 8),
        ('Guantes Desechables (caja)', 5000, 5, 3),
    ]

    for nombre, p_venta, stock, minimo in productos_data:
        producto, created = Producto.objects.get_or_create(
            nombre=nombre,
            defaults={
                'precio_venta': p_venta,
                'stock_actual': stock,
                'stock_minimo': minimo,
            }
        )
        if created:
            icono = "⚠️" if producto.bajo_minimo() else "✅"
            print(f"  {icono} {nombre}: Stock {stock}/{minimo}")


def crear_servicios_base():
    """Crear catálogo de servicios"""
    print("\n💇 Creando catálogo de servicios...")

    servicios_data = [
        # Nombre, Precio Base
        ('Corte Dama', 15000),
        ('Corte Caballero', 10000),
        ('Coloración Completa', 25000),
        ('Mechas', 30000),
        ('Decoloración', 35000),
        ('Tratamiento Keratina', 45000),
        ('Peinado', 18000),
        ('Maquillaje', 20000),
        ('Manicure', 8000),
        ('Pedicure', 10000),
        ('Depilación Cejas', 5000),
        ('Depilación Facial', 8000),
    ]

    for nombre, precio in servicios_data:
        servicio, created = ServicioBase.objects.get_or_create(
            nombre=nombre,
            defaults={
                'precio_base': precio,
            }
        )
        if created:
            print(f"  ✅ {nombre}: ${precio:,}")


def crear_clientes():
    """Crear clientes de prueba"""
    print("\n👥 Creando clientes...")

    # Cliente que cumple años HOY (para demo de descuento)
    hoy = date.today()

    clientes_data = [
        # Nombre, Teléfono, Fecha Nacimiento
        ('María González', '+56912345678', date(1990, hoy.month, hoy.day)),  # ¡CUMPLEAÑOS HOY!
        ('Ana Martínez', '+56987654321', date(1985, 5, 15)),
        ('Carla Rodríguez', '+56911223344', date(1992, 8, 22)),
        ('Patricia Silva', '+56955667788', date(1988, 3, 10)),
        ('Laura Fernández', '+56999887766', date(1995, 11, 30)),
        ('Sofía Torres', '+56944332211', date(1991, 7, 8)),
        ('Daniela Muñoz', '+56966778899', date(1987, 12, 25)),
        ('Camila Vargas', '+56933445566', date(1993, 4, 18)),
    ]

    for nombre, tel, fn in clientes_data:
        cliente, created = Cliente.objects.get_or_create(
            nombre=nombre,
            defaults={
                'telefono': tel,
                'fecha_nacimiento': fn,
                'activo': True
            }
        )
        if created:
            icono = "🎂" if (fn.month == hoy.month and fn.day == hoy.day) else "✅"
            print(f"  {icono} {nombre}")


def crear_colaboradores():
    """Crear colaboradores"""
    print("\n👨‍💼 Creando colaboradores...")

    colaboradores_data = [
        ('Carlos Pérez', 'Estilista Senior', 800000),
        ('Valentina López', 'Estilista', 600000),
        ('Diego Soto', 'Manicurista', 500000),
        ('María González Recep.', 'Recepcionista', 550000),
    ]

    for nombre, cargo, sueldo in colaboradores_data:
        colab, created = Colaborador.objects.get_or_create(
            nombre=nombre,
            defaults={
                'cargo': cargo,
                'sueldo': sueldo,
            }
        )
        if created:
            print(f"  ✅ {nombre} - {cargo}")


def crear_proveedores():
    """Crear proveedores"""
    print("\n🏢 Creando proveedores...")

    proveedores_data = [
        ('Distribuidora Beauty Pro', 'Juan Pérez'),
        ('Cosméticos Profesionales Ltda.', 'Ana Silva'),
        ('Importadora Hair Style', 'Pedro González'),
    ]

    for nombre, contacto in proveedores_data:
        prov, created = Proveedor.objects.get_or_create(
            nombre=nombre,
            defaults={
                'contacto': contacto,
            }
        )
        if created:
            print(f"  ✅ {nombre}")


def crear_servicios_historicos():
    """Crear algunos servicios históricos"""
    print("\n📋 Creando servicios históricos...")

    # Obtener datos necesarios
    clientes = list(Cliente.objects.all()[:5])
    servicios_base = list(ServicioBase.objects.all()[:4])
    productos = list(Producto.objects.all()[:5])

    if not clientes or not servicios_base:
        print("  ⚠️ No hay clientes o servicios base para crear histórico")
        return

    # Crear 3 servicios de ejemplo
    for i in range(3):
        cliente = clientes[i % len(clientes)]

        servicio = Servicio.objects.create(
            cliente=cliente,
            propina=2000 * (i + 1),
            total=0,  # Se calculará después
            descuento_aplicado=False
        )

        # Agregar 1-2 servicios base
        servicio.servicios_base.add(servicios_base[i % len(servicios_base)])
        if i % 2 == 0:
            servicio.servicios_base.add(servicios_base[(i + 1) % len(servicios_base)])

        # Calcular subtotal de servicios
        subtotal_servicios = sum(sb.precio_base for sb in servicio.servicios_base.all())

        # Agregar productos consumidos
        costo_productos = Decimal('0')
        for j in range(1, 3):  # 2 productos por servicio
            if j < len(productos):
                producto = productos[j]
                ConsumoProducto.objects.create(
                    servicio=servicio,
                    producto=producto,
                    cantidad=1,
                    extra=False
                )
                costo_productos += producto.precio_venta

        # Calcular total
        servicio.total = subtotal_servicios + costo_productos + servicio.propina
        servicio.save()

        print(f"  ✅ Servicio para {cliente.nombre}: ${servicio.total:,}")


def mostrar_resumen():
    """Mostrar resumen de datos creados"""
    print("\n" + "="*60)
    print("📊 RESUMEN DE DATOS CREADOS")
    print("="*60)

    print(f"\n👤 Usuarios: {User.objects.count()}")
    print(f"   - Administradores: {User.objects.filter(is_staff=True).count()}")
    print(f"   - Usuarios regulares: {User.objects.filter(is_staff=False).count()}")

    print(f"\n👥 Clientes: {Cliente.objects.count()}")
    hoy = date.today()
    cumple_hoy = Cliente.objects.filter(
        fecha_nacimiento__month=hoy.month,
        fecha_nacimiento__day=hoy.day
    ).count()
    if cumple_hoy > 0:
        print(f"   🎂 Clientes con cumpleaños HOY: {cumple_hoy}")

    print(f"\n📦 Productos: {Producto.objects.count()}")
    bajo_stock = Producto.objects.filter(stock_actual__lte=Producto.objects.values('stock_minimo')[:1]).count()
    if bajo_stock > 0:
        print(f"   ⚠️ Productos bajo stock: {bajo_stock}")

    print(f"\n💇 Servicios Base: {ServicioBase.objects.count()}")
    print(f"📋 Servicios Registrados: {Servicio.objects.count()}")
    print(f"👨‍💼 Colaboradores: {Colaborador.objects.count()}")
    print(f"🏢 Proveedores: {Proveedor.objects.count()}")

    print("\n" + "="*60)
    print("✅ DATOS DE DEMOSTRACIÓN LISTOS")
    print("="*60)

    print("\n🔐 CREDENCIALES DE ACCESO:")
    print("   Administrador: admin / admin123")
    print("   Recepcionista: recepcionista / recep123")
    print("   Estilista: estilista / estil123")

    print("\n🎯 DEMO SUGERIDA:")
    print("   1. Login con 'recepcionista / recep123'")
    print("   2. Ver Dashboard (productos bajo stock, estadísticas)")
    cliente_cumple = Cliente.objects.filter(
        fecha_nacimiento__month=hoy.month,
        fecha_nacimiento__day=hoy.day
    ).first()
    if cliente_cumple:
        print(f"   3. Registrar servicio para '{cliente_cumple.nombre}' (¡cumpleaños hoy!)")
        print("   4. Verificar descuento 20% aplicado automáticamente")
    print("   5. Revisar stock actualizado después del servicio")
    print("\n")


def main():
    """Función principal"""
    print("\n" + "="*60)
    print("🚀 CONFIGURACIÓN DE DATOS DE DEMOSTRACIÓN")
    print("   ERP Clínica Estética")
    print("="*60 + "\n")

    try:
        crear_usuarios()
        crear_productos()
        crear_servicios_base()
        crear_clientes()
        crear_colaboradores()
        crear_proveedores()
        crear_servicios_historicos()
        mostrar_resumen()

    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())
