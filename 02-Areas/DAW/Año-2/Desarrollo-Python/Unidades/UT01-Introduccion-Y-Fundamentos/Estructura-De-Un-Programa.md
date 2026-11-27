---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "Un programa sencillo es entrada, proceso y salida: pedir datos (que llegan como texto), convertirlos, calcular y mostrar; el intérprete lo ejecuta de arriba abajo"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: presentación del módulo, Actividad 0 y cierre de la UD1"
aliases: ["Entrada, proceso y salida (Python)"]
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

# Estructura de un programa

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

Un programa es una lista de instrucciones que el intérprete ejecuta **de arriba abajo**. En la UD1 todos siguen el mismo esquema: **entrada** (pedir datos al usuario, que llegan como texto), **proceso** (convertirlos al tipo adecuado y calcular con operadores) y **salida** (mostrar el resultado con un formato claro). Antes de escribirlo se puede dibujar como [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Diagramas-De-Flujo|diagrama de flujo]].

## Sintaxis

```python
# Entrada
dato = input("Mensaje: ")
# Proceso
resultado = ...
# Salida
print(resultado)
```

## Ejemplo mínimo

```python
IVA = 0.21
# Entrada
precio = float(input("Precio por unidad: "))
cantidad = int(input("Cantidad: "))
# Proceso
subtotal = precio * cantidad
total = subtotal * (1 + IVA)
# Salida
print(f"Subtotal: {subtotal:.2f} €")
print(f"Total con IVA: {total:.2f} €")
```
Con 8.50 y 3 sale `Subtotal: 25.50 €` y `Total con IVA: 30.86 €` (el ejercicio 6 de la prueba, como lo resuelve la guía de errores).

## Errores encontrados

- Usar una variable antes de crearla (el orden importa: se ejecuta de arriba abajo) → `NameError`.
- Llamar al archivo `python.py`, `random.py` o como otra librería: Python importaría tu archivo en lugar de la librería.

## Cuándo usarlo frente a alternativas

- El esquema sirve siempre; desde la UT02 el proceso incluye decisiones y bucles.

## Preguntas de repaso
¿Qué tres partes tiene un programa sencillo de la UD1?;;Entrada, proceso y salida.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Diagramas-De-Flujo|Diagramas de flujo]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Entrada-Con-Input|Entrada con input()]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Salida-Con-Print|Salida con print()]]
