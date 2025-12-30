"""
Script para inicializar datos de prueba en la base de datos
"""

from sqlalchemy.orm import Session
from app.config.database import SessionLocal, engine, Base
from app.config.security import get_password_hash
from app.models import *

# Importar modelos
from app.models.usuario import Usuario
from app.models.cliente import Cliente
from app.models.habitacion import Habitacion
from app.models.cuenta_contable import CuentaContable


def init_database():
    """Inicializar base de datos y crear datos de prueba"""
    
    print("🗑️  Eliminando tablas existentes...")
    Base.metadata.drop_all(bind=engine)
    
    print("📦 Creando tablas...")
    Base.metadata.create_all(bind=engine)
    
    db: Session = SessionLocal()
    
    try:
        print("\n👤 Creando usuarios de prueba...")
        
        # Usuario Administrador
        admin = Usuario(
            username="admin",
            email="admin@hotel.com",
            hashed_password=get_password_hash("admin123"),  # <-- Cambia aquí
            nombre="Administrador",
            apellido="Sistema",
            rol="Administrador",
            activo=True
        )
        db.add(admin)
        
        # Usuario Recepcionista
        recepcionista = Usuario(
            username="recepcion",
            email="recepcion@hotel.com",
            hashed_password=get_password_hash("recepcion123"),  # <-- Cambia aquí
            nombre="María",
            apellido="González",
            rol="Recepcionista",
            activo=True
        )
        db.add(recepcionista)
        
        # Usuario Contador
        contador = Usuario(
            username="contador",
            email="contador@hotel.com",
            hashed_password=get_password_hash("contador123"),  # <-- Cambia aquí
            nombre="Carlos",
            apellido="Ramírez",
            rol="Contador",
            activo=True
        )
        db.add(contador)
        
        # Usuario Gerencia
        gerente = Usuario(
            username="gerente",
            email="gerente@hotel.com",
            hashed_password=get_password_hash("gerente123"),  # <-- Cambia aquí
            nombre="Ana",
            apellido="Martínez",
            rol="Gerencia",
            activo=True
        )
        db.add(gerente)
        
        db.commit()
        print("✅ Usuarios creados:")
        print("   - admin / admin123 (Administrador)")
        print("   - recepcion / recepcion123 (Recepcionista)")
        print("   - contador / contador123 (Contador)")
        print("   - gerente / gerente123 (Gerencia)")
        
        print("\n🧑‍🤝‍🧑 Creando clientes de prueba...")
        
        clientes = [
            Cliente(
                nombre="Juan",
                apellido="Pérez",
                identificacion="001-010101-0001A",
                email="juan.perez@email.com",
                telefono="8888-9999",
                direccion="Managua, Nicaragua"
            ),
            Cliente(
                nombre="Laura",
                apellido="Rodríguez",
                identificacion="001-020202-0002B",
                email="laura.rodriguez@email.com",
                telefono="7777-8888",
                direccion="León, Nicaragua"
            ),
            Cliente(
                nombre="Roberto",
                apellido="Sánchez",
                identificacion="001-030303-0003C",
                email="roberto.sanchez@email.com",
                telefono="6666-7777",
                direccion="Granada, Nicaragua"
            )
        ]
        
        for cliente in clientes:
            db.add(cliente)
        
        db.commit()
        print(f"✅ {len(clientes)} clientes creados")
        
        print("\n🏨 Creando habitaciones de prueba...")
        
        habitaciones = [
            # Habitaciones Simples
            Habitacion(numero="101", tipo="Simple", precio_noche=50.00, capacidad=1, 
                      caracteristicas="1 cama individual, TV, WiFi", estado="Disponible"),
            Habitacion(numero="102", tipo="Simple", precio_noche=50.00, capacidad=1,
                      caracteristicas="1 cama individual, TV, WiFi", estado="Disponible"),
            Habitacion(numero="103", tipo="Simple", precio_noche=50.00, capacidad=1,
                      caracteristicas="1 cama individual, TV, WiFi", estado="Disponible"),
            
            # Habitaciones Dobles
            Habitacion(numero="201", tipo="Doble", precio_noche=75.00, capacidad=2,
                      caracteristicas="1 cama matrimonial, TV, WiFi, Minibar", estado="Disponible"),
            Habitacion(numero="202", tipo="Doble", precio_noche=75.00, capacidad=2,
                      caracteristicas="1 cama matrimonial, TV, WiFi, Minibar", estado="Disponible"),
            Habitacion(numero="203", tipo="Doble", precio_noche=75.00, capacidad=2,
                      caracteristicas="2 camas individuales, TV, WiFi, Minibar", estado="Disponible"),
            
            # Suites
            Habitacion(numero="301", tipo="Suite", precio_noche=150.00, capacidad=4,
                      caracteristicas="2 camas matrimoniales, Sala, TV, WiFi, Minibar, Jacuzzi", estado="Disponible"),
            Habitacion(numero="302", tipo="Suite", precio_noche=150.00, capacidad=4,
                      caracteristicas="2 camas matrimoniales, Sala, TV, WiFi, Minibar, Jacuzzi", estado="Disponible"),
            
            # Habitaciones Familiares
            Habitacion(numero="401", tipo="Familiar", precio_noche=120.00, capacidad=5,
                      caracteristicas="1 cama matrimonial, 3 camas individuales, TV, WiFi", estado="Disponible"),
            Habitacion(numero="402", tipo="Familiar", precio_noche=120.00, capacidad=5,
                      caracteristicas="1 cama matrimonial, 3 camas individuales, TV, WiFi", estado="Disponible"),
        ]
        
        for habitacion in habitaciones:
            db.add(habitacion)
        
        db.commit()
        print(f"✅ {len(habitaciones)} habitaciones creadas")
        
        print("\n📊 Creando plan de cuentas contables...")
        
        cuentas = [
            # Activos
            CuentaContable(codigo="1", nombre="ACTIVO", tipo="Activo"),
            CuentaContable(codigo="1.1", nombre="Activo Corriente", tipo="Activo", cuenta_padre_id=None),
            CuentaContable(codigo="1.1.01", nombre="Caja", tipo="Activo", cuenta_padre_id=None),
            CuentaContable(codigo="1.1.02", nombre="Bancos", tipo="Activo", cuenta_padre_id=None),
            CuentaContable(codigo="1.1.03", nombre="Cuentas por Cobrar", tipo="Activo", cuenta_padre_id=None),
            
            # Pasivos
            CuentaContable(codigo="2", nombre="PASIVO", tipo="Pasivo"),
            CuentaContable(codigo="2.1", nombre="Pasivo Corriente", tipo="Pasivo", cuenta_padre_id=None),
            CuentaContable(codigo="2.1.01", nombre="Cuentas por Pagar", tipo="Pasivo", cuenta_padre_id=None),
            CuentaContable(codigo="2.1.02", nombre="Impuestos por Pagar", tipo="Pasivo", cuenta_padre_id=None),
            
            # Patrimonio
            CuentaContable(codigo="3", nombre="PATRIMONIO", tipo="Patrimonio"),
            CuentaContable(codigo="3.1", nombre="Capital Social", tipo="Patrimonio", cuenta_padre_id=None),
            CuentaContable(codigo="3.2", nombre="Utilidades Acumuladas", tipo="Patrimonio", cuenta_padre_id=None),
            
            # Ingresos
            CuentaContable(codigo="4", nombre="INGRESOS", tipo="Ingreso"),
            CuentaContable(codigo="4.1", nombre="Ingresos Operacionales", tipo="Ingreso", cuenta_padre_id=None),
            CuentaContable(codigo="4.1.01", nombre="Ingresos por Hospedaje", tipo="Ingreso", cuenta_padre_id=None),
            CuentaContable(codigo="4.1.02", nombre="Ingresos por Servicios", tipo="Ingreso", cuenta_padre_id=None),
            
            # Egresos
            CuentaContable(codigo="5", nombre="EGRESOS", tipo="Egreso"),
            CuentaContable(codigo="5.1", nombre="Gastos Operacionales", tipo="Egreso", cuenta_padre_id=None),
            CuentaContable(codigo="5.1.01", nombre="Salarios", tipo="Egreso", cuenta_padre_id=None),
            CuentaContable(codigo="5.1.02", nombre="Servicios Básicos", tipo="Egreso", cuenta_padre_id=None),
            CuentaContable(codigo="5.1.03", nombre="Mantenimiento", tipo="Egreso", cuenta_padre_id=None),
        ]
        
        for cuenta in cuentas:
            db.add(cuenta)
        
        db.commit()
        print(f"✅ {len(cuentas)} cuentas contables creadas")
        
        print("\n✅ Base de datos inicializada correctamente!")
        print("\n🔑 Credenciales de acceso:")
        print("=" * 50)
        print("Usuario: admin | Contraseña: admin123")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n❌ Error inicializando base de datos: {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("=" * 60)
    print("  INICIALIZADOR DE BASE DE DATOS - Sistema de Reservas")
    print("=" * 60)
    init_database()
