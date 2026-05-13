"""Simulaciones válidas e inválidas para probar estabilidad del sistema."""

from __future__ import annotations

from .cliente import Cliente
from .excepciones import SistemaFJError
from .gestor import SistemaGestion
from .logger_config import logger
from .servicio import AlquilerEquipo, AsesoriaEspecializada, ReservaSala


def ejecutar_caso(numero: int, descripcion: str, funcion):
    """Ejecuta un caso de prueba sin detener el programa ante errores."""
    print(f"\nCaso {numero}: {descripcion}")
    try:
        resultado = funcion()
    except SistemaFJError as error:
        logger.error("Caso %s controlado con error: %s", numero, error, exc_info=True)
        print(f"Resultado: ERROR CONTROLADO -> {error}")
        return None
    except Exception as error:
        logger.critical("Caso %s produjo error inesperado: %s", numero, error, exc_info=True)
        print(f"Resultado: ERROR INESPERADO -> {error}")
        return None
    else:
        logger.info("Caso %s ejecutado correctamente.", numero)
        print(f"Resultado: OK -> {resultado}")
        return resultado
    finally:
        logger.debug("Finalizó la simulación del caso %s.", numero)


def ejecutar_simulaciones() -> None:
    """Ejecuta al menos 10 operaciones completas válidas e inválidas."""
    sistema = SistemaGestion()

    cliente_1 = ejecutar_caso(
        1,
        "Registrar cliente válido",
        lambda: sistema.registrar_cliente(
            Cliente("Laura Gómez", "1020304050", "laura.gomez@email.com", "3104567890")
        ).resumen(),
    )

    ejecutar_caso(
        2,
        "Registrar cliente con documento inválido",
        lambda: sistema.registrar_cliente(
            Cliente("Carlos Ruiz", "ABC123", "carlos@email.com", "3001234567")
        ).resumen(),
    )

    ejecutar_caso(
        3,
        "Registrar cliente con correo inválido",
        lambda: sistema.registrar_cliente(
            Cliente("Marta León", "987654321", "correo-invalido", "3007654321")
        ).resumen(),
    )

    sala = ejecutar_caso(
        4,
        "Crear servicio válido de reserva de sala",
        lambda: sistema.agregar_servicio(
            ReservaSala("Sala Ejecutiva", 45000, capacidad=20, recursos=["Video beam", "Tablero"])
        ).detallar(),
    )

    ejecutar_caso(
        5,
        "Crear servicio con costo negativo",
        lambda: sistema.agregar_servicio(
            ReservaSala("Sala con error", -10000, capacidad=10)
        ).detallar(),
    )

    equipo = ejecutar_caso(
        6,
        "Crear servicio válido de alquiler de equipos",
        lambda: sistema.agregar_servicio(
            AlquilerEquipo("Alquiler Portátiles", 12000, tipo_equipo="Portátil", cantidad_disponible=5)
        ).detallar(),
    )

    asesoria = ejecutar_caso(
        7,
        "Crear asesoría especializada válida",
        lambda: sistema.agregar_servicio(
            AsesoriaEspecializada(
                "Asesoría Python POO", 80000, especialista="Ing. Ana Torres", area="Programación", modalidad="virtual"
            )
        ).detallar(),
    )

    reserva_exitosa = ejecutar_caso(
        8,
        "Crear, confirmar y procesar reserva exitosa",
        lambda: _crear_confirmar_procesar_reserva(
            sistema,
            sistema.clientes[0],
            sistema.servicios[0],
            duracion=3,
            impuesto=0.19,
            descuento=0.05,
            participantes=12,
            incluir_recursos=True,
        ),
    )

    ejecutar_caso(
        9,
        "Intentar reservar sala con demasiados participantes",
        lambda: sistema.crear_reserva(
            sistema.clientes[0], sistema.servicios[0], 2, participantes=200
        ).resumen(),
    )

    ejecutar_caso(
        10,
        "Intentar alquilar más equipos de los disponibles",
        lambda: sistema.crear_reserva(
            sistema.clientes[0], sistema.servicios[1], 4, cantidad=10, seguro=True
        ).resumen(),
    )

    ejecutar_caso(
        11,
        "Intentar procesar reserva sin confirmar",
        lambda: sistema.crear_reserva(
            sistema.clientes[0], sistema.servicios[2], 2, urgente=True
        ).procesar(impuesto=0.19),
    )

    ejecutar_caso(
        12,
        "Crear servicio no disponible e intentar reservarlo",
        lambda: _servicio_no_disponible(sistema),
    )

    ejecutar_caso(
        13,
        "Cancelar reserva ya procesada",
        lambda: _cancelar_reserva_procesada(sistema),
    )

    print("\nResumen final del sistema:")
    print(sistema.listar_resumen())
    print("\nRevise el archivo software_fj/logs/sistema.log para ver eventos y errores registrados.")


def _crear_confirmar_procesar_reserva(sistema, cliente, servicio, duracion, impuesto, descuento, **parametros):
    reserva = sistema.crear_reserva(cliente, servicio, duracion, **parametros)
    reserva.confirmar()
    total = reserva.procesar(impuesto=impuesto, descuento=descuento)
    return f"{reserva.resumen()} | Total pagado: {total}"


def _servicio_no_disponible(sistema):
    servicio = AsesoriaEspecializada(
        "Asesoría No Disponible", 70000, especialista="Dr. FJ", area="Arquitectura", modalidad="virtual", disponible=False
    )
    sistema.agregar_servicio(servicio)
    return sistema.crear_reserva(sistema.clientes[0], servicio, 2).resumen()


def _cancelar_reserva_procesada(sistema):
    reserva_procesada = next((r for r in sistema.reservas if r.estado.value == "Procesada"), None)
    if reserva_procesada is None:
        raise SistemaFJError("No existe una reserva procesada para cancelar.")
    reserva_procesada.cancelar("Prueba de cancelación inválida")
    return reserva_procesada.resumen()


if __name__ == "__main__":
    ejecutar_simulaciones()
