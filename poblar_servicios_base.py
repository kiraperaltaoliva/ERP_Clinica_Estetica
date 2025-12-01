import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinica_estetica.settings')
django.setup()

from erp.models import ServicioBase

servicios = [
    {"nombre": "Corte de Cabello", "precio_base": 15000},
    {"nombre": "Tinte Completo", "precio_base": 35000},
    {"nombre": "Manicura", "precio_base": 8000},
    {"nombre": "Pedicura", "precio_base": 10000},
    {"nombre": "Depilación Facial", "precio_base": 5000},
    {"nombre": "Tratamiento Capilar", "precio_base": 25000},
    {"nombre": "Maquillaje", "precio_base": 20000},
    {"nombre": "Alisado Brasileño", "precio_base": 50000},
]

print("Creando Servicios Base...")
for serv in servicios:
    sb, created = ServicioBase.objects.get_or_create(
        nombre=serv["nombre"],
        defaults={"precio_base": serv["precio_base"]}
    )
    if created:
        print(f"+ Creado: {sb.nombre} - ${sb.precio_base}")
    else:
        print(f"- Ya existe: {sb.nombre}")

print(f"\nTotal de Servicios Base: {ServicioBase.objects.count()}")
