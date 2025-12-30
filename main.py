"""
Sistema de Reservas de Hoteles (SRH) - Backend API
Tarea 02.03 - Implementación del Backend

Arquitectura: Modelo/Repositorio/Servicio/Controlador
Framework: FastAPI
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

from app.config.database import engine, Base
from app.routes.auth_router import router as auth_router
from app.routes.usuarios_router import router as usuarios_router
from app.routes.clientes_router import router as clientes_router
from app.routes.habitaciones_router import router as habitaciones_router
from app.routes.reservas_router import router as reservas_router
from app.routes.facturas_router import router as facturas_router
from app.routes.pagos_router import router as pagos_router
from app.routes.contabilidad_router import router as contabilidad_router
from app.routes.reportes_router import router as reportes_router

# Cargar variables de entorno
load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Ciclo de vida de la aplicación"""
    # Startup - Crear tablas
    print("🚀 Iniciando Sistema de Reservas de Hoteles...")
    Base.metadata.create_all(bind=engine)
    print("✅ Base de datos inicializada")
    yield
    # Shutdown
    print("👋 Cerrando aplicación...")


# Crear aplicación FastAPI
app = FastAPI(
    title="Sistema de Reservas de Hoteles - API",
    description="""
    **Backend del Sistema de Reservas de Hoteles (SRH)**
    
    Este sistema implementa una arquitectura completa para la gestión de:
    - Autenticación y Autorización (JWT)
    - Gestión de Usuarios y Roles
    - Gestión de Clientes
    - Control de Habitaciones
    - Sistema de Reservas
    - Facturación y Pagos
    - Contabilidad Integrada
    - Generación de Reportes
    
    **Arquitectura:** Modelo/Repositorio/Servicio/Controlador
    """,
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# Configuración de CORS
origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro de rutas
app.include_router(auth_router, prefix="/api")
app.include_router(usuarios_router, prefix="/api")
app.include_router(clientes_router, prefix="/api")
app.include_router(habitaciones_router, prefix="/api")
app.include_router(reservas_router, prefix="/api")
app.include_router(facturas_router, prefix="/api")
app.include_router(pagos_router, prefix="/api")
app.include_router(contabilidad_router, prefix="/api")
app.include_router(reportes_router, prefix="/api")


@app.get("/", tags=["Root"])
async def root():
    """Endpoint raíz de la API"""
    return {
        "sistema": "Sistema de Reservas de Hoteles",
        "version": "1.0.0",
        "estado": "activo",
        "documentacion": {
            "swagger": "/api/docs",
            "redoc": "/api/redoc"
        },
        "mensaje": "Bienvenido al API del Sistema de Reservas de Hoteles"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Verificación del estado del servicio"""
    return {
        "status": "healthy",
        "service": "hotel-reservas-backend",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
