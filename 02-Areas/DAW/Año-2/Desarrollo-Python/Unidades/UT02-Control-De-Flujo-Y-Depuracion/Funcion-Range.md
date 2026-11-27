---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "range genera una secuencia de enteros para recorrer con for: incluye el inicio y no el final, con un paso opcional"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§8) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["range() (Python)"]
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

# range()

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

`range()` genera una secuencia de números enteros para recorrerla con un [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|for]]. Incluye el inicio y **no incluye el final**.

## Sintaxis

| Forma | Valores | Ejemplo |
|---|---|---|
| `range(fin)` | de 0 a `fin - 1` | `range(5)` → 0, 1, 2, 3, 4 |
| `range(inicio, fin)` | de `inicio` a `fin - 1` | `range(1, 6)` → 1, 2, 3, 4, 5 |
| `range(inicio, fin, paso)` | de `paso` en `paso` | `range(2, 11, 2)` → 2, 4, 6, 8, 10 |
| paso negativo | cuenta atrás | `range(5, 0, -1)` → 5, 4, 3, 2, 1 |

## Ejemplo mínimo

```python
print(list(range(5)))          # [0, 1, 2, 3, 4]
print(list(range(1, 6)))       # [1, 2, 3, 4, 5]
print(list(range(2, 11, 2)))   # [2, 4, 6, 8, 10]
print(list(range(5, 0, -1)))   # [5, 4, 3, 2, 1]
# list() solo sirve aquí para ver los valores; en un for no hace falta
```

## Errores encontrados

- Para ir de 1 a N, `range(1, N)` se queda en N - 1: es `range(1, N + 1)`.
- `range()` con un decimal → `TypeError: 'float' object cannot be interpreted as an integer`. Pasa al usar `float(input())`: se convierte con `int()`.
- Paso negativo con inicio menor que el final (`range(1, 5, -1)`): secuencia vacía, el `for` no hace nada.

## Cuándo usarlo frente a alternativas

- **Con `for`:** cuando hay que recorrer números (contar, tablas, intentos).
- **Sin `range`:** para recorrer un texto o una lista, `for` directamente sobre ella (UT03).
- **Con [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|while]]:** no se usa; ahí el cambio de la variable se escribe a mano.

## Preguntas de repaso
¿Qué valores genera `range(2, 11, 2)`?;;2, 4, 6, 8 y 10: el final no se incluye.
`range` para recorrer de 1 a N, ambos incluidos;;`range(1, N + 1)`
`range` para una cuenta atrás de 5 a 1;;`range(5, 0, -1)`

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|Bucle for]]: donde se usa
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|Acumuladores y contadores]]: sumar del 1 al N
