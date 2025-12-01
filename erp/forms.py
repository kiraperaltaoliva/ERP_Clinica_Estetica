from django import forms
from django.forms import inlineformset_factory
from django.core.exceptions import ValidationError
from .models import Cliente, Producto, Servicio, ServicioBase, ConsumoProducto, Colaborador, Proveedor


class ClienteForm(forms.ModelForm):
    """Formulario para crear y editar clientes"""

    class Meta:
        model = Cliente
        fields = ['nombre', 'telefono', 'fecha_nacimiento', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+56912345678'}),
            'fecha_nacimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'nombre': 'Nombre',
            'telefono': 'Teléfono',
            'fecha_nacimiento': 'Fecha de Nacimiento',
            'activo': 'Cliente Activo',
        }

    def clean_telefono(self):
        """Valida que el teléfono tenga al menos 8 dígitos"""
        telefono = self.cleaned_data.get('telefono')
        # Eliminar espacios y caracteres especiales para contar solo dígitos
        digitos = ''.join(filter(str.isdigit, telefono))
        if len(digitos) < 8:
            raise ValidationError("El teléfono debe tener al menos 8 dígitos")
        return telefono


class ProductoForm(forms.ModelForm):
    """Formulario para crear y editar productos"""

    class Meta:
        model = Producto
        fields = ['nombre', 'precio_venta', 'stock_actual', 'stock_minimo', 'imagen_url']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Champú Anticaspa'}),
            'precio_venta': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'stock_actual': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'stock_minimo': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'imagen_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
        }
        labels = {
            'nombre': 'Nombre del Producto',
            'precio_venta': 'Precio de Venta',
            'stock_actual': 'Stock Actual',
            'stock_minimo': 'Stock Mínimo',
            'imagen_url': 'URL de Imagen (opcional)',
        }


class ServicioBaseForm(forms.ModelForm):
    """Formulario para crear y editar servicios base (catálogo)"""

    class Meta:
        model = ServicioBase
        fields = ['nombre', 'precio_base']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Corte de Cabello'}),
            'precio_base': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
        }
        labels = {
            'nombre': 'Nombre del Servicio',
            'precio_base': 'Precio Base',
        }


class ServicioForm(forms.ModelForm):
    """Formulario para registrar un servicio a un cliente"""

    class Meta:
        model = Servicio
        fields = ['cliente', 'servicios_base', 'propina']
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-control'}),
            'servicios_base': forms.CheckboxSelectMultiple(),
            'propina': forms.NumberInput(attrs={'class': 'form-control', 'step': '1', 'min': '0', 'value': '0', 'placeholder': '0'}),
        }
        labels = {
            'cliente': 'Cliente',
            'servicios_base': 'Servicios a Realizar',
            'propina': 'Propina (Opcional)',
        }


class ConsumoProductoForm(forms.ModelForm):
    """Formulario para registrar productos consumidos en un servicio"""

    class Meta:
        model = ConsumoProducto
        fields = ['producto', 'cantidad', 'extra']
        widgets = {
            'producto': forms.Select(attrs={'class': 'form-control producto-select'}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control cantidad-input', 'min': '1', 'value': '1'}),
            'extra': forms.CheckboxInput(attrs={'class': 'form-check-input extra-checkbox'}),
        }
        labels = {
            'producto': 'Producto',
            'cantidad': 'Cantidad',
            'extra': 'Extra',
        }


class ColaboradorForm(forms.ModelForm):
    """Formulario para crear y editar colaboradores"""

    class Meta:
        model = Colaborador
        fields = ['nombre', 'cargo', 'sueldo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'cargo': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('', 'Seleccione un cargo'),
                ('Estilista', 'Estilista'),
                ('Recepcionista', 'Recepcionista'),
                ('Administrador', 'Administrador'),
            ]),
            'sueldo': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
        }
        labels = {
            'nombre': 'Nombre',
            'cargo': 'Cargo',
            'sueldo': 'Sueldo',
        }


class ProveedorForm(forms.ModelForm):
    """Formulario para crear y editar proveedores"""

    class Meta:
        model = Proveedor
        fields = ['nombre', 'contacto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la empresa'}),
            'contacto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono o email'}),
        }
        labels = {
            'nombre': 'Nombre del Proveedor',
            'contacto': 'Contacto',
        }


ConsumoProductoFormSet = inlineformset_factory(
    Servicio,
    ConsumoProducto,
    form=ConsumoProductoForm,
    extra=1,
    can_delete=True,
    min_num=0,
    validate_min=False,
)
