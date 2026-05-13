"""Modelo Reserva con control de estados y manejo de excepciones."""

from __future__ import annotations

from enum import Enum

from .cliente import Cliente
from .entidad import EntidadSistema
from .excepciones import (
    CalculoInconsistenteError,
    DatosInvalidosError,
    OperacionNoPermitidaError,
    ParametroFaltanteError,
    ReservaInvalidaError,
    ServicioNoDisponibleError,
)
from .logger_config import logger
from .servicio import Servicio


class EstadoReserva(Enum):
    """Estados permitidos para una reserva."""

    PENDIENTE = "Pendiente"
    CONFIRMADA = "Confirmada"
    CANCELADA = "Cancelada"
    PROCESADA = "Procesada"


class Reserva(EntidadSistema):
    """Integra cliente, servicio, duración y estado de la reserva."""

    def __init__(self, cliente: Cliente, servicio: Servicio, duracion_horas: float, **parametros) -> None:
        super().__init__(f"Reserva-{cliente.nombre if isinstance(cliente, Cliente) else 'sin-cliente'}")
        self.cliente = cliente
        self.servicio = servicio
        self.duracion_horas = duracion_horas
        self.parametros = parametros
        self.estado = EstadoReserva.PENDIENTE
        self.costo_total = 0.0
        self.validar()
        logger.info("Reserva creada en estado pendiente: %s", self.resumen())

    @property
    def duracion_horas(self) -> float:
        return self.__duracion_horas

    @duracion_horas.setter
    def duracion_horas(self, valor: float) -> None:
        try:
            duracion = float(valor)
        except (TypeError, ValueError) as error:
            raise DatosInvalidosError("La duración debe ser numérica.") from error
        if duracion <= 0:
            raise DatosInvalidosError("La duración de la reserva debe ser mayor que cero.")
        self.__duracion_horas = duracion

    def validar(self) -> bool:
        """Valida que la reserva tenga cliente, servicio y duración correctos."""
        if self.cliente is None:
            raise ParametroFaltanteError("La reserva requiere un cliente.")
        if self.servicio is None:
            raise ParametroFaltanteError("La reserva requiere un servicio.")
        if not isinstance(self.cliente, Cliente):
            raise DatosInvalidosError("El cliente asignado no es válido.")
        if not isinstance(self.servicio, Servicio):
            raise DatosInvalidosError("El servicio asignado no es válido.")
        self.servicio.validar_parametros(duracion_horas=self.duracion_horas, **self.parametros)
        return True

    def confirmar(self) -> bool:
        """Confirma una reserva pendiente."""
        try:
            if self.estado != EstadoReserva.PENDIENTE:
                raise OperacionNoPermitidaError("Solo se pueden confirmar reservas pendientes.")
            self.servicio.validar_disponibilidad()
        except (OperacionNoPermitidaError, ServicioNoDisponibleError) as error:
            logger.error("Error al confirmar reserva %s: %s", self.id, error, exc_info=True)
            raise
        else:
            self.estado = EstadoReserva.CONFIRMADA
            logger.info("Reserva confirmada correctamente: %s", self.id)
            return True
        finally:
            logger.debug("Finalizó intento de confirmación para reserva %s", self.id)

    def cancelar(self, motivo: str = "Sin motivo especificado") -> bool:
        """Cancela una reserva cuando el estado lo permite."""
        try:
            if self.estado == EstadoReserva.PROCESADA:
                raise OperacionNoPermitidaError("No se puede cancelar una reserva ya procesada.")
            if self.estado == EstadoReserva.CANCELADA:
                raise OperacionNoPermitidaError("La reserva ya se encuentra cancelada.")
        except OperacionNoPermitidaError as error:
            logger.warning("Cancelación inválida para reserva %s: %s", self.id, error, exc_info=True)
            raise
        else:
            self.estado = EstadoReserva.CANCELADA
            logger.info("Reserva cancelada: %s | Motivo: %s", self.id, motivo)
            return True
        finally:
            logger.debug("Finalizó intento de cancelación para reserva %s", self.id)

    def procesar(self, impuesto: float = 0.0, descuento: float = 0.0) -> float:
        """Procesa la reserva y calcula el costo total.

        Incluye try/except/else/finally y encadenamiento de excepciones.
        """
        try:
            if self.estado != EstadoReserva.CONFIRMADA:
                raise OperacionNoPermitidaError("Solo se pueden procesar reservas confirmadas.")

            self.costo_total = self.servicio.calcular_costo(
                self.duracion_horas,
                impuesto=impuesto,
                descuento=descuento,
                **self.parametros,
            )
        except (DatosInvalidosError, ServicioNoDisponibleError, CalculoInconsistenteError, OperacionNoPermitidaError) as error:
            logger.error("No se pudo procesar la reserva %s: %s", self.id, error, exc_info=True)
            raise ReservaInvalidaError("No se pudo procesar la reserva por una condición inválida.") from error
        else:
            self.estado = EstadoReserva.PROCESADA
            logger.info("Reserva procesada correctamente: %s | Total: %.2f", self.id, self.costo_total)
            return self.costo_total
        finally:
            logger.debug("Finalizó intento de procesamiento para reserva %s", self.id)

    def resumen(self) -> str:
        """Retorna un resumen legible de la reserva."""
        return (
            f"Reserva(id={self.id}, cliente={self.cliente.nombre}, servicio={self.servicio.nombre}, "
            f"duracion={self.duracion_horas}, estado={self.estado.value}, total={self.costo_total})"
        )
