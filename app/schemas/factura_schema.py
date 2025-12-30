"""
Schemas para Factura
"""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class FacturaBase(BaseModel):
    """Base de Factura"""
    reserva_id: int


class FacturaCreate(FacturaBase):
    """Schema para crear factura"""
    descuentos: Optional[float] = 0.0


class FacturaResponse(BaseModel):
    """Schema de respuesta de factura"""
    id: int
    numero_factura: str
    reserva_id: int
    subtotal: float
    impuestos: float
    descuentos: float
    total: float
    fecha_emision: datetime
    
    class Config:
        from_attributes = True

class FacturaUpdate(BaseModel):
    """Schema para actualizar factura"""
    descuentos: Optional[float] = None
    
    class Config:
        from_attributes = True
