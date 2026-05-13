"""Gestor principal con listas internas de clientes, servicios y reservas."""

from __future__ import annotations

from .cliente import Cliente
from .excepciones import DatosInvalidosError, ReservaInvalidaError
from .logger_config import logger
from .reserva import Reserva
from .servicio import Servicio


class SistemaGestion:
    """Sistema integral sin base de datos para administrar Software FJ."""

    def __init__(self) -> None:
        self.clientes: list[Cliente] = []
        self.servicios: list[Servicio] = []
        self.reservas: list[Reserva] = []
        logger.info("Sistema de gestión inicializado.")

    def registrar_cliente(self, cliente: Cliente) -> Cliente:
        """Registra un cliente en la lista interna."""
        try:
            if not isinstance(cliente, Cliente):
                raise DatosInvalidosError("Solo se pueden registrar objetos Cliente.")
            if any(c.documento == cliente.documento for c in self.clientes):
                raise DatosInvalidosError("Ya existe un cliente con el mismo documento.")
        except DatosInvalidosError as error:
            logger.error("Error al registrar cliente: %s", error, exc_info=True)
            raise
        else:
            self.clientes.append(cliente)
            logger.info("Cliente registrado en el sistema: %s", cliente.resumen())
            return cliente
        finally:
            logger.debug("Finalizó operación registrar_cliente.")

    def agregar_servicio(self, servicio: Servicio) -> Servicio:
        """Agrega un servicio especializado a la lista interna."""
        try:
            if not isinstance(servicio, Servicio):
                raise DatosInvalidosError("Solo se pueden agregar objetos Servicio.")
            if any(s.nombre.lower() == servicio.nombre.lower() for s in self.servicios):
                raise DatosInvalidosError("Ya existe un servicio con el mismo nombre.")
        except DatosInvalidosError as error:
            logger.error("Error al agregar servicio: %s", error, exc_info=True)
            raise
        else:
            self.servicios.append(servicio)
            logger.info("Servicio agregado al sistema: %s", servicio.resumen())
            return servicio
        finally:
            logger.debug("Finalizó operación agregar_servicio.")

    def crear_reserva(self, cliente: Cliente, servicio: Servicio, duracion_horas: float, **parametros) -> Reserva:
        """Crea una reserva y la guarda en lista interna."""
        try:
            reserva = Reserva(cliente, servicio, duracion_horas, **parametros)
        except Exception as error:
            logger.error("Error al crear reserva: %s", error, exc_info=True)
            raise ReservaInvalidaError("No fue posible crear la reserva.") from error
        else:
            self.reservas.append(reserva)
            logger.info("Reserva agregada al sistema: %s", reserva.resumen())
            return reserva
        finally:
            logger.debug("Finalizó operación crear_reserva.")

    def buscar_cliente_por_documento(self, documento: str) -> Cliente | None:
        """Busca un cliente por número de documento."""
        return next((cliente for cliente in self.clientes if cliente.documento == str(documento)), None)

    def listar_resumen(self) -> str:
        """Retorna el resumen general del sistema."""
        return (
            f"Clientes: {len(self.clientes)} | "
            f"Servicios: {len(self.servicios)} | "
            f"Reservas: {len(self.reservas)}"
        )
