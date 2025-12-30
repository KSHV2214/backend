"""Casos de prueba basados en unittest para el repositorio de clientes."""

import unittest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config.database import Base
from app.models.cliente import Cliente
from app.repositories.cliente_repository import ClienteRepository


class ClienteRepositoryTestCase(unittest.TestCase):
    """Verifica las operaciones CRUD proporcionadas por ClienteRepository."""

    @classmethod
    def setUpClass(cls):
        cls.engine = create_engine(
            "sqlite:///:memory:",
            connect_args={"check_same_thread": False}
        )
        Base.metadata.create_all(bind=cls.engine)
        cls.SessionLocal = sessionmaker(bind=cls.engine, autocommit=False, autoflush=False)
        cls.repo = ClienteRepository()

    @classmethod
    def tearDownClass(cls):
        Base.metadata.drop_all(bind=cls.engine)
        cls.engine.dispose()

    def setUp(self):
        self.db = self.SessionLocal()

    def tearDown(self):
        self.db.query(Cliente).delete()
        self.db.commit()
        self.db.close()

    def _build_cliente_payload(self, **override):
        data = {
            "nombre": "Juan",
            "apellido": "Pérez",
            "identificacion": "ID-001",
            "email": "juan@example.com",
            "telefono": "099999999",
            "direccion": "Av. Siempre Viva",
        }
        data.update(override)
        return data

    def test_create_and_get_by_id(self):
        cliente = self.repo.create(self.db, self._build_cliente_payload())
        fetched = self.repo.get_by_id(self.db, cliente.id)
        self.assertIsNotNone(fetched)
        self.assertEqual(fetched.identificacion, "ID-001")

    def test_get_by_identificacion(self):
        self.repo.create(self.db, self._build_cliente_payload(identificacion="ABC-123", email="otro@example.com"))
        fetched = self.repo.get_by_identificacion(self.db, "ABC-123")
        self.assertIsNotNone(fetched)
        self.assertEqual(fetched.email, "otro@example.com")

    def test_update_cliente(self):
        cliente = self.repo.create(self.db, self._build_cliente_payload())
        updated = self.repo.update(self.db, cliente.id, {"telefono": "022345678"})
        self.assertEqual(updated.telefono, "022345678")

    def test_delete_cliente(self):
        cliente = self.repo.create(self.db, self._build_cliente_payload())
        result = self.repo.delete(self.db, cliente.id)
        self.assertTrue(result)
        self.assertIsNone(self.repo.get_by_id(self.db, cliente.id))


if __name__ == "__main__":
    unittest.main()
