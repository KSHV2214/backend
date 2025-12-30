"""Pruebas que demuestran el uso de la librería mockito para Python."""

from datetime import datetime
from types import SimpleNamespace

import pytest
from mockito import unstub, verify, when

import app.repositories.cliente_repository as cliente_repo_module
from app.schemas.cliente_schema import ClienteUpdate
from app.services.cliente_service import cliente_service


@pytest.fixture(autouse=True)
def cleanup_mocks():
    """Garantiza que los stubs de mockito se limpien después de cada prueba."""
    yield
    unstub()


def _fake_cliente(**override):
    base = {
        "id": 1,
        "nombre": "María",
        "apellido": "Salazar",
        "identificacion": "CLI-200",
        "email": "maria@example.com",
        "telefono": "098111222",
        "direccion": "Ciudad Jardín",
        "reservas": [],
        "created_at": datetime.utcnow(),
    }
    base.update(override)
    return SimpleNamespace(**base)


def test_search_uses_mockito_to_delegate():
    db = object()
    fake_results = [_fake_cliente()]
    when(cliente_repo_module.cliente_repository).search(db, "Maria").thenReturn(fake_results)

    responses = cliente_service.search(db, "Maria")

    assert len(responses) == 1
    assert responses[0].identificacion == "CLI-200"
    verify(cliente_repo_module.cliente_repository, times=1).search(db, "Maria")


def test_update_uses_mockito_for_email_validation():
    db = object()
    existing_cliente = _fake_cliente(id=2, identificacion="CLI-201", email="old@example.com")
    updated_cliente = _fake_cliente(id=2, telefono="022334455", email="new@example.com")

    when(cliente_repo_module.cliente_repository).get_by_id(db, 2).thenReturn(existing_cliente)
    when(cliente_repo_module.cliente_repository).get_by_email(db, "new@example.com").thenReturn(None)
    when(cliente_repo_module.cliente_repository).update(db, 2, {"telefono": "022334455", "email": "new@example.com"}).thenReturn(updated_cliente)

    response = cliente_service.update(
        db,
        2,
        ClienteUpdate(telefono="022334455", email="new@example.com")
    )

    assert response.telefono == "022334455"
    verify(cliente_repo_module.cliente_repository, times=1).update(db, 2, {"telefono": "022334455", "email": "new@example.com"})
