# Sistema Integral de Gestión de Clientes, Servicios y Reservas - Software FJ

Proyecto académico de Programación 213023. El sistema implementa programación orientada a objetos y manejo robusto de excepciones para gestionar clientes, servicios y reservas sin usar bases de datos.

## Características

- Clase abstracta general `EntidadSistema`.
- Clase `Cliente` con encapsulación y validaciones.
- Clase abstracta `Servicio`.
- Servicios especializados:
  - `ReservaSala`
  - `AlquilerEquipo`
  - `AsesoriaEspecializada`
- Clase `Reserva` con estados: pendiente, confirmada, cancelada y procesada.
- Excepciones personalizadas.
- Uso de `try/except`, `try/except/else`, `try/finally` y encadenamiento de excepciones.
- Archivo de logs en `software_fj/logs/sistema.log`.
- Mínimo 10 simulaciones válidas e inválidas.
- Gestión en memoria mediante listas internas.

## Estructura

```text
software_fj_fase4/
├── README.md
├── documentacion/
│   └── documento_entrega_base.md
└── software_fj/
    ├── __init__.py
    ├── cliente.py
    ├── entidad.py
    ├── excepciones.py
    ├── gestor.py
    ├── logger_config.py
    ├── main.py
    ├── reserva.py
    ├── servicio.py
    ├── simulaciones.py
    └── logs/
        └── .gitkeep
```

## Ejecución

Desde la carpeta raíz del proyecto, ejecutar:

```bash
python -m software_fj.main
```

También puede ejecutarse directamente el módulo de simulaciones:

```bash
python -m software_fj.simulaciones
```

## Logs

Los eventos y errores se registran en:

```text
software_fj/logs/sistema.log
```

## Recomendación para GitHub

Se sugiere que cada integrante cree una rama propia:

```bash
git checkout -b feature/nombre-integrante
```

Ejemplo de commits:

```bash
git add .
git commit -m "Implementa clase Cliente con validaciones"
git commit -m "Agrega servicios especializados y polimorfismo"
git commit -m "Implementa simulaciones y archivo de logs"
```

## Estudiante y tutor

- Estudiante: Sebastian Nope Bechara
- Tutor: Luis Abdul Samaca CH

## Enlace del repositorio

https://github.com/sebastian-nope/Fase-4-UNAD-Programacion
