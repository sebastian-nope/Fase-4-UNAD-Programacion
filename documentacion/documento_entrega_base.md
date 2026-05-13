# Documento de entrega - Fase 4

## Portada

Universidad Nacional Abierta y a Distancia - UNAD  
Escuela de Ciencias Básicas, Tecnología e Ingeniería - ECBTI  
Programa: Ingeniería de Sistemas  
Curso: Programación  
Código: 213023  
Fase 4 - Componente práctico: Prácticas simuladas  

Título: Sistema Integral de Gestión de Clientes, Servicios y Reservas para Software FJ  

Integrantes:  
- Integrante 1  
- Integrante 2  
- Integrante 3  
- Integrante 4  
- Integrante 5  

Tutor:  
Grupo:  
Fecha:  

## Introducción

El presente trabajo desarrolla un sistema integral orientado a objetos para la empresa Software FJ, cuyo propósito es gestionar clientes, servicios y reservas sin emplear motores de bases de datos. La solución se construye mediante clases, objetos, listas internas y archivos de registro, permitiendo representar de manera modular los elementos principales del sistema y controlar su funcionamiento a través de validaciones estrictas.

El proyecto aplica los principios fundamentales de la programación orientada a objetos, como abstracción, encapsulación, herencia y polimorfismo. Para ello, se define una clase abstracta general, una clase Cliente con protección de datos personales, una clase abstracta Servicio y tres servicios especializados: reserva de salas, alquiler de equipos y asesorías especializadas. También se implementa una clase Reserva encargada de relacionar clientes y servicios, administrar estados y procesar costos.

Un componente central del sistema es el manejo robusto de excepciones. La aplicación incorpora excepciones personalizadas, bloques try/except, try/except/else, try/except/finally, encadenamiento de excepciones y generación de logs. Esto permite que los errores derivados de datos inválidos, servicios no disponibles, reservas incorrectas o cálculos inconsistentes sean tratados de forma controlada, evitando que el programa se detenga durante su ejecución.

Finalmente, el sistema incluye simulaciones válidas e inválidas que evidencian la estabilidad de la aplicación, el registro de eventos importantes y la capacidad de continuar funcionando ante fallos controlados. Con ello, se demuestra la aplicación práctica de la programación orientada a objetos y del manejo avanzado de errores en una solución funcional, organizada y extensible.

## Enlace del repositorio en GitHub

Pegar aquí el enlace del repositorio.

## Conclusiones

El desarrollo del sistema permitió aplicar de forma práctica los principios de la programación orientada a objetos, estructurando la solución en clases abstractas, clases derivadas y objetos con responsabilidades claras. La separación entre clientes, servicios, reservas, excepciones y gestión general favoreció un diseño modular, comprensible y fácil de mantener.

La implementación de encapsulación en la clase Cliente y de validaciones en los servicios permitió controlar la calidad de los datos ingresados al sistema. Esto redujo el riesgo de operaciones incorrectas y facilitó el tratamiento de escenarios inválidos, como documentos mal formados, correos incorrectos, costos negativos, servicios no disponibles o reservas con parámetros inconsistentes.

El uso de herencia y polimorfismo en la jerarquía de servicios permitió definir una estructura común para todos los servicios y, al mismo tiempo, adaptar el cálculo de costos y las validaciones a las características particulares de cada servicio especializado. Esto hace que el sistema pueda ampliarse en el futuro con nuevos tipos de servicios sin modificar de manera significativa la arquitectura existente.

El manejo avanzado de excepciones fortaleció la estabilidad de la aplicación. Mediante excepciones personalizadas, bloques try/except/else/finally, encadenamiento de errores y registro en archivo de logs, el sistema logró responder ante fallos sin interrumpir su ejecución. Las simulaciones realizadas evidenciaron que los errores pueden ser controlados, documentados y analizados posteriormente.

El trabajo colaborativo mediante GitHub permite organizar el desarrollo del proyecto, registrar los aportes de los integrantes y mantener trazabilidad de los cambios realizados. El uso de commits descriptivos, ramas, documentación y estructura ordenada contribuye a una entrega más profesional y coherente con las buenas prácticas de programación.

## Referencias bibliográficas

Cuevas Álvarez, A. (2016). *Python 3: curso práctico*. RA-MA Editorial. https://elibro-net.bibliotecavirtual.unad.edu.co/es/ereader/unad/106404?page=373

Python Software Foundation. (2024). *Errores y excepciones*. En *El tutorial de Python 3.12*. https://docs.python.org/es/3.12/tutorial/errors.html

Romano, F., Baka, B., & Phillips, D. (2019). *Getting started with Python: Understand key data structures and use Python in object-oriented programming*. Packt Publishing.

Silva, F. D. (2025). *Basics of using GitHub* [Objeto virtual de información OVI]. Repositorio Institucional UNAD. https://repository.unad.edu.co/handle/10596/75882

Zambrano, J. P. (2025). *Introducción al uso de GitHub* [Objeto virtual de información OVI]. Repositorio Institucional UNAD. https://repository.unad.edu.co/handle/10596/75876
