from django.db import models
from django.core.exceptions import ValidationError
from datetime import date
from decimal import Decimal


class Cliente(models.Model):
    """Modelo para almacenar información de clientes"""
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    fecha_nacimiento = models.DateField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'


class Producto(models.Model):
    """Modelo para almacenar productos e inventario"""
    nombre = models.CharField(max_length=100)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    stock_actual = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=0)
    imagen_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.nombre

    def bajo_minimo(self):
        """Verifica si el stock está bajo el mínimo establecido"""
        return self.stock_actual <= self.stock_minimo

    def clean(self):
        """Validación para evitar stocks negativos"""
        if self.stock_actual < 0:
            raise ValidationError('El stock actual no puede ser negativo')
        if self.stock_minimo < 0:
            raise ValidationError('El stock mínimo no puede ser negativo')

    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'


class ServicioBase(models.Model):
    """Catálogo de servicios ofrecidos (Corte, Tinte, Manicura, etc.)"""
    nombre = models.CharField(max_length=100)
    precio_base = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = 'Servicio Base'
        verbose_name_plural = 'Servicios Base'


class Servicio(models.Model):
    """Modelo para registrar servicios prestados a clientes"""
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    servicios_base = models.ManyToManyField('ServicioBase', blank=True)
    propina = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    descuento_aplicado = models.BooleanField(default=False)

    def __str__(self):
        return f"Servicio #{self.id} - {self.cliente.nombre}"

    def aplicar_descuento(self, subtotal_servicios, costo_productos):
        """
        Aplica un descuento del 20% al subtotal de servicios (NO a productos ni propina)
        si es el cumpleaños del cliente.
        Retorna True si se aplicó el descuento, False en caso contrario.
        """
        if self.cliente.fecha_nacimiento.month == date.today().month and \
           self.cliente.fecha_nacimiento.day == date.today().day:
            # Descuento solo sobre servicios, NO sobre productos ni propina
            subtotal_con_descuento = subtotal_servicios * Decimal('0.80')
            self.total = subtotal_con_descuento + costo_productos + self.propina
            self.descuento_aplicado = True
            return True
        return False

    def descontar_stock(self):
        """
        Descuenta del inventario los productos consumidos en este servicio.
        Actualiza el stock de cada producto asociado.
        """
        consumos = ConsumoProducto.objects.filter(servicio=self)
        for consumo in consumos:
            consumo.producto.stock_actual -= consumo.cantidad
            consumo.producto.save()

    class Meta:
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'


class ConsumoProducto(models.Model):
    """Productos consumidos en un servicio específico"""
    servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
    extra = models.BooleanField(default=False, help_text='Marcar si se utilizó más producto de lo normal')

    def __str__(self):
        extra_text = " (EXTRA)" if self.extra else ""
        return f"{self.cantidad} de {self.producto.nombre}{extra_text} en servicio {self.servicio.id}"

    def costo_total(self):
        """Calcula el costo total del consumo (cantidad * precio_venta)"""
        return self.cantidad * self.producto.precio_venta

    class Meta:
        verbose_name = 'Consumo de Producto'
        verbose_name_plural = 'Consumos de Productos'


class Colaborador(models.Model):
    """Modelo para empleados/colaboradores de la clínica"""
    nombre = models.CharField(max_length=100)
    cargo = models.CharField(max_length=50)  # Ej: Estilista, Recepcionista
    sueldo = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} ({self.cargo})"

    class Meta:
        verbose_name = 'Colaborador'
        verbose_name_plural = 'Colaboradores'


class Proveedor(models.Model):
    """Modelo para proveedores de productos"""
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = 'Proveedor'
        verbose_name_plural = 'Proveedores'
