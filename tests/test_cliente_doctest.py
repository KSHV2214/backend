"""Doctests sencillos para la entidad Cliente.

>>> from app.models.cliente import Cliente
>>> cliente = Cliente(
...     nombre="Juan",
...     apellido="Pérez",
...     identificacion="ABC123",
...     email="juan@example.com",
... )
>>> cliente.nombre, cliente.apellido
('Juan', 'Pérez')
>>> str(cliente)
'<Cliente Juan Pérez - ABC123>'
"""

import doctest


def load_tests(loader, tests, ignore):
    """Permite que unittest y pytest ejecuten este módulo doctest."""
    tests.addTests(doctest.DocTestSuite())
    return tests
