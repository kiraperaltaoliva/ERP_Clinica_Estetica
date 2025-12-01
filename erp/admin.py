from django.contrib import admin
from .models import Cliente, Producto, Servicio, ServicioBase, ConsumoProducto, Colaborador, Proveedor

# Configuración personalizada del admin de Producto
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio_venta', 'stock_actual', 'stock_minimo', 'estado_stock')
    search_fields = ('nombre',)
    list_filter = ('stock_actual',)

    @admin.display(description='Estado')
    def estado_stock(self, obj):
        """Muestra si el producto está bajo mínimo"""
        if obj.bajo_minimo():
            return 'BAJO MINIMO'
        return 'Stock OK'

# Configuración personalizada del admin de Cliente
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'fecha_nacimiento', 'activo')
    search_fields = ('nombre', 'telefono')
    list_filter = ('activo',)

# Configuración personalizada del admin de Servicio
@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha', 'total')
    list_filter = ('fecha',)
    search_fields = ('cliente__nombre',)
    filter_horizontal = ('servicios_base',)

# Configuración personalizada del admin de ServicioBase
@admin.register(ServicioBase)
class ServicioBaseAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio_base')
    search_fields = ('nombre',)

# Configuración personalizada del admin de ConsumoProducto
@admin.register(ConsumoProducto)
class ConsumoProductoAdmin(admin.ModelAdmin):
    list_display = ('servicio', 'producto', 'cantidad')
    list_filter = ('producto',)
    search_fields = ('producto__nombre',)

# Configuración personalizada del admin de Colaborador
@admin.register(Colaborador)
class ColaboradorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'cargo', 'sueldo')
    list_filter = ('cargo',)
    search_fields = ('nombre',)

# Configuración personalizada del admin de Proveedor
@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'contacto')
    search_fields = ('nombre', 'contacto')
