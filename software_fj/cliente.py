"""Modelo Cliente con validaciones robustas y encapsulación."""

from __future__ import annotations

import re

from .entidad import EntidadSistema
from .excepciones import DatosInvalidosError, ParametroFaltanteError
from .logger_config import logger


class Cliente(EntidadSistema):
    """Representa un cliente de Software FJ.

    Los datos personales se manejan mediante atributos privados y propiedades
    con validaciones, aplicando encapsulación.
    """

    PATRON_CORREO = re.compile(r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$")

    def __init__(self, nombre: str, documento: str, correo: str, telefono: str) -> None:
        super().__init__(nombre)
        self.__documento = ""
        self.__correo = ""
        self.__telefono = ""
        self.documento = documento
        self.correo = correo
        self.telefono = telefono
        self.validar()
        logger.info("Cliente creado correctamente: %s", self.resumen())

    @property
    def documento(self) -> str:
        """Retorna el documento del cliente."""
        return self.__documento

    @documento.setter
    def documento(self, valor: str) -> None:
        """Valida que el documento sea numérico y tenga longitud suficiente."""
        if valor is None or str(valor).strip() == "":
            raise ParametroFaltanteError("El documento del cliente es obligatorio.")
        valor = str(valor).strip()
        if not valor.isdigit():
            raise DatosInvalidosError("El documento solo debe contener números.")
        if len(valor) < 6 or len(valor) > 12:
            raise DatosInvalidosError("El documento debe tener entre 6 y 12 dígitos.")
        self.__documento = valor

    @property
    def correo(self) -> str:
        """Retorna el correo del cliente."""
        return self.__correo

    @correo.setter
    def correo(self, valor: str) -> None:
        """Valida el formato del correo electrónico."""
        if valor is None or str(valor).strip() == "":
            raise ParametroFaltanteError("El correo del cliente es obligatorio.")
        valor = str(valor).strip().lower()
        if not self.PATRON_CORREO.match(valor):
            raise DatosInvalidosError("El correo electrónico no tiene un formato válido.")
        self.__correo = valor

    @property
    def telefono(self) -> str:
        """Retorna el teléfono del cliente."""
        return self.__telefono

    @telefono.setter
    def telefono(self, valor: str) -> None:
        """Valida el número de teléfono."""
        if valor is None or str(valor).strip() == "":
            raise ParametroFaltanteError("El teléfono del cliente es obligatorio.")
        valor = str(valor).strip()
        if not valor.isdigit():
            raise DatosInvalidosError("El teléfono solo debe contener números.")
        if len(valor) < 7 or len(valor) > 10:
            raise DatosInvalidosError("El teléfono debe tener entre 7 y 10 dígitos.")
        self.__telefono = valor

    def validar(self) -> bool:
        """Valida la integridad mínima del cliente."""
        if not all([self.nombre, self.documento, self.correo, self.telefono]):
            raise DatosInvalidosError("El cliente tiene datos incompletos.")
        return True

    def resumen(self) -> str:
        """Retorna un resumen del cliente sin exponer datos innecesarios."""
        return f"Cliente(id={self.id}, nombre={self.nombre}, documento={self.documento}, correo={self.correo})"
