"""Clases base abstractas para entidades generales del sistema."""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from uuid import uuid4

from .excepciones import DatosInvalidosError


class EntidadSistema(ABC):
    """Clase abstracta general para entidades del sistema.

    Proporciona identificador único, nombre, fecha de creación y contratos
    abstractos que deben cumplir las clases derivadas.
    """

    def __init__(self, nombre: str) -> None:
        self.__id = str(uuid4())[:8]
        self.__fecha_creacion = datetime.now()
        self.__nombre = ""
        self.nombre = nombre

    @property
    def id(self) -> str:
        """Retorna el identificador interno de la entidad."""
        return self.__id

    @property
    def fecha_creacion(self) -> datetime:
        """Retorna la fecha de creación de la entidad."""
        return self.__fecha_creacion

    @property
    def nombre(self) -> str:
        """Retorna el nombre de la entidad."""
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Valida y asigna el nombre de la entidad."""
        if not isinstance(valor, str) or not valor.strip():
            raise DatosInvalidosError("El nombre es obligatorio y debe ser texto.")
        if len(valor.strip()) < 3:
            raise DatosInvalidosError("El nombre debe tener mínimo 3 caracteres.")
        self.__nombre = valor.strip()

    @abstractmethod
    def validar(self) -> bool:
        """Valida la consistencia de la entidad."""

    @abstractmethod
    def resumen(self) -> str:
        """Retorna un resumen legible de la entidad."""
