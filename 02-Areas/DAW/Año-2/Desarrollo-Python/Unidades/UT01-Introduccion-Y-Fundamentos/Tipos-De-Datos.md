---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "int (entero), float (decimal), str (texto entre comillas) y bool (True o False); type() dice el tipo y una operación entre int y float da float"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: cierre de la UD1 y Python Helper"
aliases: ["Tipos de datos (Python)"]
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

# Tipos de datos básicos

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

El **tipo** dice qué clase de valor es: **`int`** (entero), **`float`** (con decimales, punto decimal), **`str`** (texto entre comillas) y **`bool`** (`True` o `False`). `type(valor)` lo dice. Al operar `int` con `float`, el resultado es `float`, pero las variables originales no cambian: la operación crea un valor nuevo.

## Sintaxis

```python
type(19)       # <class 'int'>
type(1.68)     # <class 'float'>
type("19")     # <class 'str'>
type(True)     # <class 'bool'>
5 + 2.5        # 7.5 (float)
```

## Ejemplo mínimo

```python
a = 5
b = a + 2.5
print(type(a), type(b), b)
```
Salida: `<class 'int'> <class 'float'> 7.5`: `a` sigue siendo `int`.

## Errores encontrados

- `"19"` con comillas es texto, no número: no se puede sumar a un entero ([[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|conversión de tipos]]).
- Decimales con coma (`3,99`): en Python es punto (`3.99`); con coma sale una tupla o un error.

## Cuándo usarlo frente a alternativas

- `int` para contar (edades, cantidades); `float` para medir (precios, alturas); `str` para texto; `bool` para sí/no.

## Preguntas de repaso
¿Qué tipo de dato tienen `"Lucía"`, `19`, `1.68` y `True`?;;`str`, `int`, `float` y `bool`.
¿Qué tipo tiene el resultado de `5 + 2.5`?;;`float` (7.5); las variables originales no cambian de tipo.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Variables-Y-Literales|Variables y literales]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|Conversión de tipos]]
