import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinica_estetica.settings')
django.setup()

from erp.models import Producto

productos = [
    {"nombre": "Shampoo Premium", "precio_venta": 3000, "stock_actual": 50, "stock_minimo": 10},
    {"nombre": "Acondicionador", "precio_venta": 2500, "stock_actual": 40, "stock_minimo": 10},
    {"nombre": "Tinte Negro", "precio_venta": 8000, "stock_actual": 25, "stock_minimo": 5},
    {"nombre": "Tinte Castaño", "precio_venta": 8000, "stock_actual": 25, "stock_minimo": 5},
    {"nombre": "Tinte Rubio", "precio_venta": 8000, "stock_actual": 25, "stock_minimo": 5},
    {"nombre": "Oxidante 20 Vol", "precio_venta": 2000, "stock_actual": 30, "stock_minimo": 8},
    {"nombre": "Mascarilla Hidratante", "precio_venta": 4000, "stock_actual": 20, "stock_minimo": 5},
    {"nombre": "Cera para Cejas", "precio_venta": 1500, "stock_actual": 35, "stock_minimo": 10},
    {"nombre": "Esmalte Gel", "precio_venta": 3500, "stock_actual": 60, "stock_minimo": 15},
    {"nombre": "Removedor de Esmalte", "precio_venta": 1200, "stock_actual": 45, "stock_minimo": 10},
]

print("Creando Productos...")
for prod in productos:
    p, created = Producto.objects.get_or_create(
        nombre=prod["nombre"],
        defaults={
            "precio_venta": prod["precio_venta"],
            "stock_actual": prod["stock_actual"],
            "stock_minimo": prod["stock_minimo"]
        }
    )
    if created:
        print(f"+ Creado: {p.nombre} - ${p.precio_venta} (Stock: {p.stock_actual})")
    else:
        print(f"- Ya existe: {p.nombre}")

print(f"\nTotal de Productos: {Producto.objects.count()}")
