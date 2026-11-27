---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "El usuario es la persona y el cliente el programa que actúa por ella (el navegador); lo inmediato y visual va en el cliente y lo sensible y los datos centrales en el servidor"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["Cliente y servidor (JavaScript)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/javascript, flashcards/dwec]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Cliente y servidor

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

El **usuario** es la persona; el **cliente** es el programa que actúa por ella (el navegador). El **servidor** recibe peticiones, aplica lógica, consulta datos y responde. Lo **inmediato y visual** se hace en el cliente (JavaScript en el navegador); lo **sensible** y los **datos centrales**, en el servidor. Las aplicaciones reales combinan los dos.

## Sintaxis

| | Cliente (navegador) | Servidor |
|---|---|---|
| Dónde corre | En el equipo del usuario | En la infraestructura remota |
| Qué hace | Interfaz, respuesta al instante, cambiar el documento cargado | Lógica que no debe exponerse, base de datos, autenticación y permisos |
| Ejemplos | Abrir un menú, validar un campo antes de enviarlo, actualizar un contador | Comprobar el stock, registrar una compra, comprobar credenciales |

Recorrido: el usuario pide un recurso → el navegador crea la petición → el servidor la procesa → responde → el navegador interpreta y muestra.

## Ejemplo mínimo

Al pulsar "añadir al carrito", el contador visual puede cambiar en el cliente, pero **confirmar el pedido y comprobar el stock** necesitan al servidor.

Cómo verificarlo: en F12 → Network, el cambio del contador no genera petición; confirmar el pedido, sí.

## Errores encontrados

- **Confundir usuario (la persona) con cliente (el navegador)**, o decir que el navegador consulta la base de datos (examen UD1, guía de errores del examen).

## Cuándo usarlo frente a alternativas

- Cliente para la experiencia (respuesta inmediata); servidor para todo lo que deba ser fiable o secreto. Validar en el cliente no evita validar en el servidor.

## Preguntas de repaso
¿Qué diferencia hay entre usuario y cliente?;;El usuario es la persona; el cliente es el programa que actúa por ella, normalmente el navegador.
Pon un ejemplo de tarea que se resuelve en el cliente y otra que necesita al servidor;;Cliente: cambiar el color de un botón o actualizar un contador visual. Servidor: comprobar el stock o registrar una compra.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Navegador-Como-Plataforma|El navegador como plataforma]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Seguridad-Del-Codigo-Cliente|Seguridad del código cliente]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 de DWES]]: el mismo ciclo desde el servidor
