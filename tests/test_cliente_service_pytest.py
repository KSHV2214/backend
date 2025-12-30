"""Pruebas con pytest sobre la capa de servicio de clientes."""

import pytest
from fastapi import HTTPException, status

from app.schemas.cliente_schema import ClienteCreate
from app.services.cliente_service import cliente_service


@pytest.fixture()
def cliente_payload():
    """Retorna un payload válido para reutilizar en múltiples pruebas."""
    return {
        "nombre": "Laura",
        "apellido": "Gómez",
        "identificacion": "CLI-100",
        "email": "laura@example.com",
        "telefono": "099876543",
        "direccion": "Av. Central 123",
    }


def test_create_cliente_happy_path(db_session, cliente_payload):
    response = cliente_service.create(db_session, ClienteCreate(**cliente_payload))
    assert response.nombre == "Laura"
    assert response.id is not None


def test_create_cliente_duplicate_identificacion(db_session, cliente_payload):
    cliente_service.create(db_session, ClienteCreate(**cliente_payload))
    with pytest.raises(HTTPException) as exc:
        cliente_service.create(
            db_session,
            ClienteCreate(**{**cliente_payload, "email": "nuevo@example.com"})
        )
    assert exc.value.status_code == status.HTTP_400_BAD_REQUEST
    assert "identificación" in exc.value.detail.lower()


def test_create_cliente_duplicate_email(db_session, cliente_payload):
    cliente_service.create(db_session, ClienteCreate(**cliente_payload))
    with pytest.raises(HTTPException) as exc:
        cliente_service.create(
            db_session,
            ClienteCreate(**{**cliente_payload, "identificacion": "CLI-101"})
        )
    assert exc.value.status_code == status.HTTP_400_BAD_REQUEST
    assert "email" in exc.value.detail.lower()


def test_get_by_id_not_found(db_session):
    with pytest.raises(HTTPException) as exc:
        cliente_service.get_by_id(db_session, 999)
    assert exc.value.status_code == status.HTTP_404_NOT_FOUND
    assert "no encontrado" in exc.value.detail.lower()
