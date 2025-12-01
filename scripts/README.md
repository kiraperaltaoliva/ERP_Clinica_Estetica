# Scripts de Demostración

## 📋 Descripción

Esta carpeta contiene scripts para preparar el entorno de demostración del ERP Clínica Estética.

---

## 🚀 Uso Rápido

### Windows

Desde el **directorio raíz del proyecto**, ejecutar:

```cmd
preparar_demo.bat
```

Este script automáticamente:
1. ✅ Verifica Python
2. ✅ Limpia base de datos anterior
3. ✅ Aplica migraciones
4. ✅ Crea directorios necesarios
5. ✅ Carga datos de demostración
6. ✅ Recolecta archivos estáticos
7. ✅ Ofrece iniciar servidor

---

## 📦 Datos Creados

### Usuarios (3)
| Usuario | Contraseña | Rol |
|---------|------------|-----|
| `admin` | `admin123` | Administrador |
| `recepcionista` | `recep123` | Recepcionista |
| `estilista` | `estil123` | Estilista |

### Clientes (8)
- 1 cliente con **cumpleaños HOY** (para demo de descuento)
- 7 clientes adicionales con diferentes fechas

### Productos (12)
- Shampoo Profesional
- Acondicionador
- Tinte Castaño ⚠️ (BAJO STOCK: 3/5)
- Tinte Rubio ⚠️ (BAJO STOCK: 2/5)
- Decolorante
- Peróxido 20vol
- Peróxido 30vol
- Mascarilla Keratina
- Aceite de Argán
- Cera Modeladora
- Spray Fijador
- Guantes Desechables

### Servicios Base (12)
- Corte Dama ($15.000)
- Corte Caballero ($10.000)
- Coloración Completa ($25.000)
- Mechas ($30.000)
- Decoloración ($35.000)
- Tratamiento Keratina ($45.000)
- Peinado ($18.000)
- Maquillaje ($20.000)
- Manicure ($8.000)
- Pedicure ($10.000)
- Depilación Cejas ($5.000)
- Depilación Facial ($8.000)

### Servicios Históricos (3)
- 3 servicios de ejemplo con productos consumidos

### Colaboradores (4)
- Carlos Pérez - Estilista Senior
- Valentina López - Estilista
- Diego Soto - Manicurista
- María González - Recepcionista

### Proveedores (3)
- Distribuidora Beauty Pro
- Cosméticos Profesionales Ltda.
- Importadora Hair Style

---

## 🎯 Flujo de Demostración Sugerido

### 1. Login (30 seg)
```
URL: http://127.0.0.1:8000/login/
Usuario: recepcionista
Contraseña: recep123
```

### 2. Dashboard (30 seg)
- Mostrar KPIs (clientes, productos, servicios)
- Resaltar **2 productos bajo stock** (alerta roja)
- Mostrar accesos rápidos

### 3. Registrar Servicio con Descuento (2 min)
```
1. Click "Registrar Servicio"
2. Cliente: María González (¡cumpleaños hoy!)
3. Servicio Base: Corte Dama ($15.000)
4. Agregar Producto: Shampoo ($7.000)
5. Propina: $2.000
6. TOTAL CALCULADO:
   - Servicios: $15.000
   - Descuento 20%: -$3.000
   - Productos: $7.000
   - Propina: $2.000
   - TOTAL: $21.000 ✅
7. Guardar → Mensaje "¡FELIZ CUMPLEAÑOS María!"
```

### 4. Ver Detalle del Servicio (30 seg)
- Mostrar desglose completo
- Flag "Descuento Aplicado: Sí"
- Stock actualizado (Shampoo: 15 → 14)

### 5. Consultar Productos Bajo Stock (30 seg)
```
Navegación: Productos → Bajo Stock Mínimo
Mostrar:
- Tinte Castaño: 3/5 ⚠️
- Tinte Rubio: 2/5 ⚠️
```

---

## 🔧 Scripts Disponibles

### `setup_demo.py`
Script Python que crea todos los datos de demostración.

**Ejecución directa**:
```bash
python scripts/setup_demo.py
```

**Funciones**:
- `crear_usuarios()` - Crea admin, recepcionista, estilista
- `crear_productos()` - Carga 12 productos con stock
- `crear_servicios_base()` - Carga catálogo de servicios
- `crear_clientes()` - Crea 8 clientes (1 con cumpleaños hoy)
- `crear_colaboradores()` - Crea 4 colaboradores
- `crear_proveedores()` - Crea 3 proveedores
- `crear_servicios_historicos()` - Crea 3 servicios de ejemplo

---

## ⚠️ Notas Importantes

### Sobre el Cliente de Cumpleaños
El script **automáticamente** crea un cliente cuyo cumpleaños es **el día actual**. Esto garantiza que la demo del descuento siempre funcione.

**Cliente creado**:
```python
Cliente(
    nombre='María González',
    rut='12345678-9',
    fecha_nacimiento=date(1990, HOY.month, HOY.day)  # ← Mes y día de hoy
)
```

### Sobre Productos Bajo Stock
Se crean intencionalmente 2 productos con stock bajo el mínimo:
- **Tinte Castaño**: 3 unidades (mínimo: 5)
- **Tinte Rubio**: 2 unidades (mínimo: 5)

Esto permite demostrar las **alertas automáticas** en el dashboard.

---

## 🔄 Reiniciar Demostración

Si necesitas **resetear** los datos y empezar de nuevo:

```cmd
preparar_demo.bat
```

El script:
1. Eliminará `db.sqlite3`
2. Creará nueva base de datos
3. Cargará datos frescos

**⚠️ ADVERTENCIA**: Esto borrará TODOS los datos existentes.

---

## 🐛 Resolución de Problemas

### Error: "Python no está instalado"
**Solución**: Instalar Python 3.10+ desde https://www.python.org/downloads/

### Error: "No se encuentra manage.py"
**Solución**: Ejecutar el script desde el directorio raíz del proyecto:
```cmd
cd d:\Kira\Clinica_Estetica
preparar_demo.bat
```

### Error: "Fallo al aplicar migraciones"
**Solución**:
1. Eliminar `db.sqlite3` manualmente
2. Ejecutar:
   ```cmd
   py manage.py makemigrations
   py manage.py migrate
   python scripts\setup_demo.py
   ```

### Error: "ModuleNotFoundError: No module named 'erp'"
**Solución**: Ejecutar desde el directorio correcto y asegurar que `erp` esté en `INSTALLED_APPS`.

---

## 📞 Soporte

Para problemas con los scripts, contactar al equipo de desarrollo.

---

**Última actualización**: Noviembre 2025
**Versión**: 1.0
