"""Servicios abstractos y especializados de Software FJ."""

from __future__ import annotations

from abc import abstractmethod

from .entidad import EntidadSistema
from .excepciones import (
    CalculoInconsistenteError,
    DatosInvalidosError,
    ParametroFaltanteError,
    ServicioNoDisponibleError,
)
from .logger_config import logger


class Servicio(EntidadSistema):
    """Clase abstracta base para los servicios de la empresa."""

    def __init__(self, nombre: str, costo_base: float, disponible: bool = True) -> None:
        super().__init__(nombre)
        self.__costo_base = 0.0
        self.__disponible = bool(disponible)
        self.costo_base = costo_base

    @property
    def costo_base(self) -> float:
        """Retorna el costo base del servicio."""
        return self.__costo_base

    @costo_base.setter
    def costo_base(self, valor: float) -> None:
        """Valida y asigna el costo base."""
        try:
            valor_float = float(valor)
        except (TypeError, ValueError) as error:
            raise DatosInvalidosError("El costo base debe ser numérico.") from error
        if valor_float <= 0:
            raise DatosInvalidosError("El costo base debe ser mayor que cero.")
        self.__costo_base = valor_float

    @property
    def disponible(self) -> bool:
        """Indica si el servicio está disponible."""
        return self.__disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza la disponibilidad del servicio."""
        self.__disponible = bool(disponible)
        logger.info("Disponibilidad actualizada para servicio %s: %s", self.nombre, self.disponible)

    def validar_disponibilidad(self) -> bool:
        """Valida si el servicio está disponible para ser reservado."""
        if not self.disponible:
            raise ServicioNoDisponibleError(f"El servicio '{self.nombre}' no está disponible.")
        return True

    def _aplicar_ajustes(self, subtotal: float, impuesto: float = 0.0, descuento: float = 0.0) -> float:
        """Aplica impuesto y descuento al subtotal.

        Este método funciona como variante de cálculo con parámetros opcionales,
        simulando sobrecarga de métodos en Python.
        """
        try:
            subtotal = float(subtotal)
            impuesto = float(impuesto)
            descuento = float(descuento)
        except (TypeError, ValueError) as error:
            raise CalculoInconsistenteError("Subtotal, impuesto y descuento deben ser numéricos.") from error

        if subtotal <= 0:
            raise CalculoInconsistenteError("El subtotal debe ser mayor que cero.")
        if impuesto < 0 or impuesto > 1:
            raise CalculoInconsistenteError("El impuesto debe estar entre 0 y 1.")
        if descuento < 0 or descuento > 1:
            raise CalculoInconsistenteError("El descuento debe estar entre 0 y 1.")

        total = subtotal * (1 + impuesto) * (1 - descuento)
        if total <= 0:
            raise CalculoInconsistenteError("El total calculado no puede ser menor o igual a cero.")
        return round(total, 2)

    def validar(self) -> bool:
        """Valida los datos generales del servicio."""
        if not self.nombre:
            raise DatosInvalidosError("El servicio debe tener nombre.")
        if self.costo_base <= 0:
            raise DatosInvalidosError("El servicio debe tener costo base válido.")
        return True

    @abstractmethod
    def validar_parametros(self, **parametros) -> bool:
        """Valida parámetros particulares del servicio."""

    @abstractmethod
    def calcular_costo(self, duracion_horas: float, impuesto: float = 0.0, descuento: float = 0.0, **parametros) -> float:
        """Calcula el costo del servicio con parámetros opcionales."""

    @abstractmethod
    def detallar(self) -> str:
        """Describe el servicio especializado."""

    def resumen(self) -> str:
        """Retorna un resumen del servicio."""
        estado = "disponible" if self.disponible else "no disponible"
        return f"Servicio(id={self.id}, nombre={self.nombre}, costo_base={self.costo_base}, estado={estado})"


class ReservaSala(Servicio):
    """Servicio especializado para reserva de salas."""

    def __init__(self, nombre: str, costo_base: float, capacidad: int, recursos: list[str] | None = None, disponible: bool = True) -> None:
        super().__init__(nombre, costo_base, disponible)
        self.capacidad = self._validar_entero_positivo(capacidad, "capacidad")
        self.recursos = recursos or []
        self.validar()
        logger.info("Servicio ReservaSala creado: %s", self.detallar())

    @staticmethod
    def _validar_entero_positivo(valor: int, campo: str) -> int:
        try:
            entero = int(valor)
        except (TypeError, ValueError) as error:
            raise DatosInvalidosError(f"{campo} debe ser entero.") from error
        if entero <= 0:
            raise DatosInvalidosError(f"{campo} debe ser mayor que cero.")
        return entero

    def validar_parametros(self, **parametros) -> bool:
        self.validar_disponibilidad()
        duracion = float(parametros.get("duracion_horas", 0))
        participantes = int(parametros.get("participantes", 1))
        if duracion <= 0 or duracion > 12:
            raise DatosInvalidosError("La duración de reserva de sala debe estar entre 1 y 12 horas.")
        if participantes <= 0:
            raise DatosInvalidosError("La cantidad de participantes debe ser mayor que cero.")
        if participantes > self.capacidad:
            raise DatosInvalidosError("La cantidad de participantes supera la capacidad de la sala.")
        return True

    def calcular_costo(self, duracion_horas: float, impuesto: float = 0.0, descuento: float = 0.0, **parametros) -> float:
        participantes = int(parametros.get("participantes", 1))
        incluir_recursos = bool(parametros.get("incluir_recursos", True))
        self.validar_parametros(duracion_horas=duracion_horas, participantes=participantes)
        recargo_recursos = len(self.recursos) * 5000 if incluir_recursos else 0
        recargo_participantes = max(0, participantes - 10) * 1000
        subtotal = self.costo_base * float(duracion_horas) + recargo_recursos + recargo_participantes
        return self._aplicar_ajustes(subtotal, impuesto, descuento)

    def detallar(self) -> str:
        return f"Reserva de sala '{self.nombre}' con capacidad {self.capacidad} y recursos {self.recursos}"


class AlquilerEquipo(Servicio):
    """Servicio especializado para alquiler de equipos."""

    def __init__(self, nombre: str, costo_base: float, tipo_equipo: str, cantidad_disponible: int, disponible: bool = True) -> None:
        super().__init__(nombre, costo_base, disponible)
        if not tipo_equipo or not str(tipo_equipo).strip():
            raise ParametroFaltanteError("El tipo de equipo es obligatorio.")
        self.tipo_equipo = str(tipo_equipo).strip()
        self.cantidad_disponible = self._validar_cantidad(cantidad_disponible)
        self.validar()
        logger.info("Servicio AlquilerEquipo creado: %s", self.detallar())

    @staticmethod
    def _validar_cantidad(valor: int) -> int:
        try:
            entero = int(valor)
        except (TypeError, ValueError) as error:
            raise DatosInvalidosError("La cantidad disponible debe ser entera.") from error
        if entero <= 0:
            raise DatosInvalidosError("La cantidad disponible debe ser mayor que cero.")
        return entero

    def validar_parametros(self, **parametros) -> bool:
        self.validar_disponibilidad()
        duracion = float(parametros.get("duracion_horas", 0))
        cantidad = int(parametros.get("cantidad", 1))
        if duracion <= 0 or duracion > 72:
            raise DatosInvalidosError("El alquiler debe tener duración entre 1 y 72 horas.")
        if cantidad <= 0:
            raise DatosInvalidosError("La cantidad solicitada debe ser mayor que cero.")
        if cantidad > self.cantidad_disponible:
            raise ServicioNoDisponibleError("No hay suficientes equipos disponibles.")
        return True

    def calcular_costo(self, duracion_horas: float, impuesto: float = 0.0, descuento: float = 0.0, **parametros) -> float:
        cantidad = int(parametros.get("cantidad", 1))
        seguro = bool(parametros.get("seguro", False))
        self.validar_parametros(duracion_horas=duracion_horas, cantidad=cantidad)
        recargo_seguro = cantidad * 8000 if seguro else 0
        subtotal = self.costo_base * float(duracion_horas) * cantidad + recargo_seguro
        return self._aplicar_ajustes(subtotal, impuesto, descuento)

    def detallar(self) -> str:
        return f"Alquiler de {self.tipo_equipo}; disponibles: {self.cantidad_disponible}"


class AsesoriaEspecializada(Servicio):
    """Servicio especializado para asesorías profesionales."""

    MODALIDADES_VALIDAS = {"virtual", "presencial", "hibrida"}

    def __init__(self, nombre: str, costo_base: float, especialista: str, area: str, modalidad: str, disponible: bool = True) -> None:
        super().__init__(nombre, costo_base, disponible)
        if not especialista or not str(especialista).strip():
            raise ParametroFaltanteError("El especialista es obligatorio.")
        if not area or not str(area).strip():
            raise ParametroFaltanteError("El área de asesoría es obligatoria.")
        modalidad = str(modalidad).strip().lower()
        if modalidad not in self.MODALIDADES_VALIDAS:
            raise DatosInvalidosError("La modalidad debe ser virtual, presencial o hibrida.")
        self.especialista = str(especialista).strip()
        self.area = str(area).strip()
        self.modalidad = modalidad
        self.validar()
        logger.info("Servicio AsesoriaEspecializada creado: %s", self.detallar())

    def validar_parametros(self, **parametros) -> bool:
        self.validar_disponibilidad()
        duracion = float(parametros.get("duracion_horas", 0))
        if duracion <= 0 or duracion > 8:
            raise DatosInvalidosError("La asesoría debe tener duración entre 1 y 8 horas.")
        return True

    def calcular_costo(self, duracion_horas: float, impuesto: float = 0.0, descuento: float = 0.0, **parametros) -> float:
        urgente = bool(parametros.get("urgente", False))
        self.validar_parametros(duracion_horas=duracion_horas)
        multiplicador = 1.25 if urgente else 1.0
        subtotal = self.costo_base * float(duracion_horas) * multiplicador
        return self._aplicar_ajustes(subtotal, impuesto, descuento)

    def detallar(self) -> str:
        return f"Asesoría {self.modalidad} en {self.area}, especialista: {self.especialista}"
