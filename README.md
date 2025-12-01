# ERP Clínica Estética

Sistema de gestión para clínica estética desarrollado con Django 5.2 LTS.

## ⚠️ Requisitos Importantes

**Python**: Se requiere **Python 3.10 o superior** (soporta hasta Python 3.14)

Django 5.2 LTS es compatible con Python 3.10, 3.11, 3.12, 3.13 y 3.14.

## Instalación Rápida

### 1. Verificar versión de Python

```bash
python --version
# Debe mostrar Python 3.10.x o superior
```

### 2. Clonar repositorio y crear entorno virtual

```bash
git clone <url-repositorio>
cd Clinica_Estetica

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

```bash
# Copiar archivo de ejemplo
copy .env.example .env  # Windows
# cp .env.example .env  # Linux/Mac

# Editar .env y configurar SECRET_KEY
```

### 5. Migraciones y servidor

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Accede a http://127.0.0.1:8000

## Documentación

- [CLAUDE.md](CLAUDE.md) - Instrucciones para Claude Code
- [SECURITY.md](SECURITY.md) - Políticas de seguridad
- [DEPLOYMENT.md](DEPLOYMENT.md) - Guía de despliegue en producción
- [SEGURIDAD_IMPLEMENTADA.md](SEGURIDAD_IMPLEMENTADA.md) - Estado de seguridad actual

## Tecnologías

- Django 5.2.8 (LTS)
- SQLite3 (desarrollo) / PostgreSQL (producción)
- Bootstrap 5
- Python 3.10+ (compatible con Python 3.14)
