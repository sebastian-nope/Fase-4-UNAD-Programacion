"""Excepciones personalizadas del sistema Software FJ."""


class SistemaFJError(Exception):
    """Excepción base para errores controlados del sistema."""


class DatosInvalidosError(SistemaFJError):
    """Se lanza cuando un dato ingresado no cumple las reglas de validación."""


class ParametroFaltanteError(SistemaFJError):
    """Se lanza cuando falta un parámetro obligatorio."""


class OperacionNoPermitidaError(SistemaFJError):
    """Se lanza cuando una acción no es válida para el estado actual."""


class ServicioNoDisponibleError(SistemaFJError):
    """Se lanza cuando se intenta usar un servicio no disponible."""


class ReservaInvalidaError(SistemaFJError):
    """Se lanza cuando una reserva no puede crearse o procesarse."""


class CalculoInconsistenteError(SistemaFJError):
    """Se lanza cuando el cálculo del costo produce valores inválidos."""
