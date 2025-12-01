import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinica_estetica.settings')
django.setup()

from erp.models import Servicio, ServicioBase, Cliente

print("=== SERVICIOS BASE ===")
servicios_base = ServicioBase.objects.all()
for sb in servicios_base:
    print(f"{sb.id}. {sb.nombre} - ${sb.precio_base}")

print("\n=== SERVICIOS REGISTRADOS ===")
servicios = Servicio.objects.all()
for s in servicios:
    print(f"\nServicio #{s.id}")
    print(f"  Cliente: {s.cliente.nombre}")
    print(f"  Total: ${s.total}")
    print(f"  Descuento aplicado: {s.descuento_aplicado}")
    print(f"  Servicios Base asignados:")
    for sb in s.servicios_base.all():
        print(f"    - {sb.nombre} (${sb.precio_base})")
    if s.servicios_base.count() == 0:
        print("    (ninguno)")

print("\n=== CLIENTES ===")
clientes = Cliente.objects.all()
for c in clientes:
    print(f"{c.id}. {c.nombre} - {c.fecha_nacimiento}")
