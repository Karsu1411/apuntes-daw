---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "for repite su bloque una vez por cada valor de una secuencia; para una cantidad de vueltas conocida, casi siempre con range()"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§8) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["Bucle for (Python)"]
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

# Bucle for

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

`for` repite su bloque una vez por cada valor de una secuencia, y la variable toma cada valor en orden. Se usa cuando se sabe cuántas vueltas hacen falta o qué valores recorrer; con números, casi siempre con [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Funcion-Range|range()]].

## Sintaxis

```python
for variable in secuencia:
    bloque          # se ejecuta una vez por valor
```

## Ejemplo mínimo

```python
numero = 7
for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)

for n in range(1, 11):     # for combinado con if
    if n % 2 != 0:
        print(n, "es impar")
```

## Errores encontrados

- `for i in 5:` → `TypeError: 'int' object is not iterable`. Un número no es una secuencia: `for i in range(5):`.
- Olvidar que el final de `range` no se incluye: `range(1, 10)` llega a 9.
- Cambiar la variable del `for` dentro del bloque no cambia las vueltas: en la siguiente toma el siguiente valor igualmente.

## Cuándo usarlo frente a alternativas

- **`for` frente a [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|while]]:** `for` cuando la cantidad se conoce (tabla del 1 al 10, cinco intentos); `while` cuando depende de una condición que no se sabe cuándo cambiará.
- Para recorrer un texto o una lista no hace falta `range`: `for letra in "hola":` (se ve en la UT03).

## Preguntas de repaso
¿Cuándo `while` y cuándo `for`?;;`while` cuando el número de vueltas depende de una condición; `for` cuando se conoce la cantidad de valores que recorrer.
¿Qué error da `for i in 5:` y cómo se corrige?;;`TypeError: 'int' object is not iterable`; se escribe `for i in range(5):`.
Escribe un `for` que muestre los números del 1 al 10;;`for i in range(1, 11): print(i)`

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Funcion-Range|range()]]: la secuencia de números
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while]]: la alternativa
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|Acumuladores y contadores]]: sumar y contar dentro del bucle
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]: recorrer cadenas, listas y diccionarios
