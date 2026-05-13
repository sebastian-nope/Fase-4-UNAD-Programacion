"""Configuración centralizada de logging para el sistema Software FJ."""

from __future__ import annotations

import logging
from pathlib import Path


LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_FILE = LOG_DIR / "sistema.log"


def configurar_logger() -> logging.Logger:
    """Configura y retorna el logger principal del sistema.

    El logger registra eventos y errores en archivo, sin depender de bases de datos.
    Se evita duplicar handlers cuando el módulo se importa varias veces.
    """
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("software_fj")
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    if not logger.handlers:
        formato = logging.Formatter(
            fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formato)

        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formato)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger


logger = configurar_logger()
