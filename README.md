# Sistema de Reservas de Hoteles - Backend API 🏨

Backend completo para el Sistema de Reservas de Hoteles (SRH) desarrollado con **FastAPI** siguiendo la arquitectura **Modelo/Repositorio/Servicio/Controlador**.

## 📋 Características

- ✅ **Autenticación JWT** con roles de usuario
- ✅ **Gestión de Usuarios** (Administrador, Recepcionista, Contador, Gerencia)
- ✅ **Gestión de Clientes**
- ✅ **Control de Habitaciones** con verificación de disponibilidad
- ✅ **Sistema de Reservas** (Check-in, Check-out, Cancelación)
- ✅ **Facturación Automática** con cálculo de impuestos
- ✅ **Gestión de Pagos** con múltiples métodos
- ✅ **Contabilidad Integrada** con plan de cuentas
- ✅ **Reportes Gerenciales** (Ocupación, RevPAR, Ingresos, Libro Diario)
- ✅ **Documentación Swagger** automática

## 🏗️ Arquitectura

```
┌─────────────┐
│ Controller  │  ← FastAPI Routes (REST API)
└──────┬──────┘
       │
┌──────▼──────┐
│  Service    │  ← Lógica de Negocio
└──────┬──────┘
       │
┌──────▼──────┐
│ Repository  │  ← Acceso a Datos
└──────┬──────┘
       │
┌──────▼──────┐
│   Model     │  ← Entidades (SQLAlchemy ORM)
└─────────────┘
```

## 📁 Estructura del Proyecto

```
backend/
├── app/
│   ├── config/
│   │   ├── database.py       # Configuración de SQLAlchemy
│   │   └── security.py       # Autenticación y seguridad JWT
│   ├── models/               # Entidades (ORM)
│   │   ├── usuario.py
│   │   ├── cliente.py
│   │   ├── habitacion.py
│   │   ├── reserva.py
│   │   ├── factura.py
│   │   ├── pago.py
│   │   ├── cuenta_contable.py
│   │   └── transaccion.py
│   ├── repositories/         # Capa de acceso a datos
│   │   ├── base_repository.py
│   │   ├── usuario_repository.py
│   │   ├── cliente_repository.py
│   │   ├── habitacion_repository.py
│   │   ├── reserva_repository.py
│   │   ├── factura_repository.py
│   │   ├── pago_repository.py
│   │   ├── cuenta_contable_repository.py
│   │   └── transaccion_repository.py
│   ├── services/             # Lógica de negocio
│   │   ├── auth_service.py
│   │   ├── usuario_service.py
│   │   ├── cliente_service.py
│   │   ├── habitacion_service.py
│   │   ├── reserva_service.py
│   │   ├── factura_service.py
│   │   ├── pago_service.py
│   │   ├── contabilidad_service.py
│   │   └── reporte_service.py
│   ├── routes/               # Controladores (REST API)
│   │   ├── auth_router.py
│   │   ├── usuarios_router.py
│   │   ├── clientes_router.py
│   │   ├── habitaciones_router.py
│   │   ├── reservas_router.py
│   │   ├── facturas_router.py
│   │   ├── pagos_router.py
│   │   ├── contabilidad_router.py
│   │   └── reportes_router.py
│   └── schemas/              # DTOs (Pydantic)
│       ├── common.py
│       ├── auth_schema.py
│       ├── usuario_schema.py
│       ├── cliente_schema.py
│       ├── habitacion_schema.py
│       ├── reserva_schema.py
│       ├── factura_schema.py
│       ├── pago_schema.py
│       ├── cuenta_contable_schema.py
│       └── transaccion_schema.py
├── main.py                   # Punto de entrada de la aplicación
├── init_db.py               # Script de inicialización de datos
├── requirements.txt         # Dependencias del proyecto
├── .env                     # Variables de entorno
└── README.md               # Este archivo
```

## 🚀 Instalación y Configuración

### Requisitos Previos

- Python 3.9 o superior
- pip (gestor de paquetes de Python)

### Paso 1: Clonar o ubicarse en el directorio del proyecto

```bash
cd "C:\Users\ASUS TUF GAMING F15\Desktop\Programas\backend"
```

### Paso 2: Crear entorno virtual (recomendado)

```bash
python -m venv venv
```

### Paso 3: Activar entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### Paso 4: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 5: Configurar variables de entorno

El archivo `.env` ya está creado con valores por defecto. Puedes modificarlo según tus necesidades:

```env
DATABASE_URL=sqlite:///./hotel.db
SECRET_KEY=tu_clave_secreta_super_segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

### Paso 6: Inicializar base de datos

```bash
python init_db.py
```

Este script creará:
- 4 usuarios de prueba con diferentes roles
- 3 clientes de ejemplo
- 10 habitaciones de diferentes tipos
- Plan de cuentas contables completo

### Paso 7: Ejecutar la aplicación

```bash
uvicorn main:app --reload
```

La API estará disponible en: **http://localhost:8000**

## 📖 Documentación API

Una vez ejecutando el servidor, accede a:

- **Swagger UI:** http://localhost:8000/api/docs
- **ReDoc:** http://localhost:8000/api/redoc

## 🔑 Credenciales de Prueba

Después de ejecutar `init_db.py`, puedes usar estas credenciales:

| Usuario | Contraseña | Rol |
|---------|-----------|-----|
| admin | admin123 | Administrador |
| recepcion | recepcion123 | Recepcionista |
| contador | contador123 | Contador |
| gerente | gerente123 | Gerencia |

## 📡 Endpoints Principales

### Autenticación
- `POST /api/auth/login` - Iniciar sesión
- `POST /api/auth/change-password` - Cambiar contraseña
- `GET /api/auth/me` - Obtener usuario actual

### Usuarios
- `GET /api/usuarios` - Listar usuarios
- `POST /api/usuarios` - Crear usuario
- `GET /api/usuarios/{id}` - Obtener usuario
- `PUT /api/usuarios/{id}` - Actualizar usuario
- `DELETE /api/usuarios/{id}` - Eliminar usuario

### Clientes
- `GET /api/clientes` - Listar clientes
- `POST /api/clientes` - Crear cliente
- `GET /api/clientes/search?q=texto` - Buscar clientes
- `GET /api/clientes/{id}` - Obtener cliente
- `PUT /api/clientes/{id}` - Actualizar cliente
- `DELETE /api/clientes/{id}` - Eliminar cliente

### Habitaciones
- `GET /api/habitaciones` - Listar habitaciones
- `POST /api/habitaciones` - Crear habitación
- `GET /api/habitaciones/disponibles` - Habitaciones disponibles
- `GET /api/habitaciones/{id}` - Obtener habitación
- `PUT /api/habitaciones/{id}` - Actualizar habitación
- `DELETE /api/habitaciones/{id}` - Eliminar habitación

### Reservas
- `GET /api/reservas` - Listar reservas
- `POST /api/reservas` - Crear reserva
- `GET /api/reservas/{id}` - Obtener reserva
- `GET /api/reservas/cliente/{id}` - Reservas por cliente
- `POST /api/reservas/{id}/check-in` - Hacer check-in
- `POST /api/reservas/{id}/check-out` - Hacer check-out
- `POST /api/reservas/{id}/cancelar` - Cancelar reserva

### Facturas
- `GET /api/facturas` - Listar facturas
- `POST /api/facturas` - Crear factura
- `GET /api/facturas/{id}` - Obtener factura
- `GET /api/facturas/numero/{numero}` - Obtener por número

### Pagos
- `GET /api/pagos` - Listar pagos
- `POST /api/pagos` - Registrar pago
- `GET /api/pagos/{id}` - Obtener pago
- `GET /api/pagos/factura/{id}` - Pagos de una factura
- `GET /api/pagos/factura/{id}/saldo` - Saldo pendiente

### Contabilidad
- `GET /api/contabilidad/cuentas` - Listar cuentas
- `POST /api/contabilidad/cuentas` - Crear cuenta
- `GET /api/contabilidad/cuentas/{id}` - Obtener cuenta
- `PUT /api/contabilidad/cuentas/{id}` - Actualizar cuenta
- `GET /api/contabilidad/transacciones` - Listar transacciones
- `POST /api/contabilidad/transacciones` - Crear transacción
- `GET /api/contabilidad/balance` - Balance general

### Reportes
- `GET /api/reportes/ocupacion` - Reporte de ocupación
- `GET /api/reportes/revpar` - Reporte RevPAR
- `GET /api/reportes/ingresos` - Reporte de ingresos
- `GET /api/reportes/libro-diario` - Libro diario
- `GET /api/reportes/habitaciones` - Estado de habitaciones

## 🔒 Autorización por Roles

| Endpoint | Administrador | Recepcionista | Contador | Gerencia |
|----------|--------------|---------------|----------|----------|
| Usuarios CRUD | ✅ | ❌ | ❌ | Ver |
| Clientes CRUD | ✅ | ✅ | ❌ | Ver |
| Habitaciones CRUD | ✅ | Ver | ❌ | Ver |
| Reservas CRUD | ✅ | ✅ | ❌ | Ver |
| Facturas | ✅ | ✅ | ✅ | Ver |
| Pagos | ✅ | ✅ | ✅ | Ver |
| Contabilidad | ✅ | ❌ | ✅ | Ver |
| Reportes | ✅ | ❌ | ✅ | ✅ |

## 🧪 Pruebas Automatizadas

El proyecto incluye una suite de pruebas que combina Doctest, Unittest, Pytest, Coverage.py y Mockito (versión para Python) ubicada en el directorio `tests/`.

- **Doctest:** ejecuta la documentación verificable con `python -m doctest -v tests/test_cliente_doctest.py`.
- **Unittest:** dispara los casos clásicos de la capa de repositorio con `python -m unittest discover -s tests -p "test_*_unittest.py"`.
- **Pytest:** corre toda la suite y los fixtures compartidos con `pytest -q`.
- **Coverage.py:** valida la cobertura de todo el paquete `app` con `coverage run -m pytest && coverage report -m` (configurado vía `.coveragerc`).
- **Mockito:** los dobles de prueba definidos en `tests/test_cliente_service_mockito.py` usan la librería `mockito` para verificar interacciones con los repositorios.

## 🧪 Ejemplo de Uso

### 1. Iniciar sesión

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

**Respuesta:**
```json
{
  "success": true,
  "message": "Inicio de sesión exitoso",
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer",
    "user": {
      "id": 1,
      "username": "admin",
      "email": "admin@hotel.com",
      "nombre": "Administrador",
      "apellido": "Sistema",
      "rol": "Administrador"
    }
  }
}
```

### 2. Crear una reserva

```bash
curl -X POST "http://localhost:8000/api/reservas" \
  -H "Authorization: Bearer {TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "cliente_id": 1,
    "habitacion_id": 1,
    "fecha_entrada": "2024-01-15",
    "fecha_salida": "2024-01-18"
  }'
```

## 🛠️ Tecnologías Utilizadas

- **FastAPI** - Framework web moderno y rápido
- **SQLAlchemy** - ORM para Python
- **Pydantic** - Validación de datos
- **python-jose** - Manejo de JWT
- **passlib** - Hashing de contraseñas
- **uvicorn** - Servidor ASGI
- **SQLite** - Base de datos (desarrollo)

## 📝 Notas

- La base de datos SQLite se crea automáticamente en `hotel.db`
- Para producción, se recomienda cambiar a PostgreSQL o MySQL
- Los tokens JWT expiran en 24 horas (configurable en `.env`)
- La documentación Swagger está disponible automáticamente

## 👨‍💻 Autor

**Sistema de Reservas de Hoteles - Backend**  
Tarea 02.03 - Implementación del Backend  
Framework: FastAPI  
Arquitectura: Modelo/Repositorio/Servicio/Controlador

## 📄 Licencia

Este proyecto es parte de una tarea académica.
