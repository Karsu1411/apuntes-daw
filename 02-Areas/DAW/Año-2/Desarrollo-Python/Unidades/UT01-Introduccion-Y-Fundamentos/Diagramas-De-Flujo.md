---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "Óvalo para inicio y fin, rectángulo para un proceso, paralelogramo para entrada o salida, rombo para una decisión, flechas para el orden y círculo para conectar"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: manual de diagramas de flujo"
aliases: ["Diagramas de flujo (Python)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/python, tema/programacion, flashcards/python]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Diagramas de flujo

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

Un **diagrama de flujo** dibuja un algoritmo antes de programarlo, con símbolos normalizados unidos por flechas que marcan el orden. Del diagrama al código: cada paralelogramo es un `input()` o un `print()`, cada rectángulo una asignación y cada rombo, desde la UD2, un `if` o la condición de un bucle.

## Sintaxis

| Símbolo | Forma | Uso |
|---|---|---|
| Terminal | Óvalo | Inicio y fin |
| Proceso | Rectángulo | Cálculo o asignación |
| Entrada / salida | Paralelogramo | Pedir o mostrar datos |
| Decisión | Rombo | Pregunta con salida Sí/No |
| Línea de flujo | Flecha | Orden de ejecución |
| Conector | Círculo | Unir partes del diagrama |

## Ejemplo mínimo

```mermaid
flowchart TD
    A([Inicio]) --> B[/Pedir precio y cantidad/]
    B --> C[total = precio * cantidad]
    C --> D[/Mostrar total/]
    D --> E([Fin])
```
Cómo verificarlo: cada caja del diagrama tiene su línea en el código de [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Estructura-De-Un-Programa|la estructura de un programa]].

## Errores encontrados

- Usar un rectángulo para pedir datos: entrada y salida van en paralelogramo.
- Un rombo con una sola salida: una decisión siempre tiene dos (Sí y No).

## Cuándo usarlo frente a alternativas

- Antes de programar algo con varias decisiones o bucles; para programas de tres líneas no compensa.

## Preguntas de repaso
¿Qué símbolo de diagrama de flujo representa una decisión y cuál una entrada o salida?;;Decisión: rombo. Entrada o salida: paralelogramo.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Estructura-De-Un-Programa|Estructura de un programa]]
