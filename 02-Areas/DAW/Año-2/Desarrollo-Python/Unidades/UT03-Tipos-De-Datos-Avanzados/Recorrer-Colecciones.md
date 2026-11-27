---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "for elemento in coleccion recorre cadenas, listas y tuplas elemento a elemento; con un acumulador o un contador y un if salen la suma, la media, contar y filtrar"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§7) y «Ejemplos guiados · UD3 · RA4» (§7)"
aliases: ["Recorrer listas (Python)"]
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

# Recorrer colecciones con for

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

`for elemento in coleccion:` da una vuelta por cada elemento, en orden, sin necesidad de `range()` ni índices. Combinado con los [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|acumuladores y contadores]] de la UT02 y con un `if`, salen los patrones de siempre: **sumar**, **media**, **contar** los que cumplen algo y **filtrar** (quedarse con algunos en otra lista).

## Sintaxis

```python
for nombre in ["Ana", "Luis", "Marta"]:
    print(nombre)

for i, nombre in enumerate(["Ana", "Luis"]):   # si hace falta la posición
    print(i, nombre)
```

## Ejemplo mínimo

```python
latencias = [12, 85, 40, 130, 22]
altas = []
for ms in latencias:
    if ms > 50:
        altas.append(ms)            # filtrar
print("Altas:", altas, "de", len(latencias))
print("Media:", sum(latencias) / len(latencias))
```
Salida: `Altas: [85, 130] de 5` y `Media: 57.8`.

## Errores encontrados

- `for i in range(len(lista)):` y luego `lista[i]` cuando no hace falta la posición: más largo y más fácil equivocarse. Se recorre directamente (o con `enumerate`).
- Borrar elementos de la lista **mientras** se recorre: se salta elementos. Se construye otra lista con los que se quedan.

## Cuándo usarlo frente a alternativas

- `for` directo para recorrer; `enumerate()` si se necesita la posición; [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Diccionarios|items()]] para diccionarios.

## Preguntas de repaso
Patrón para quedarse con los elementos de `datos` mayores que 50;;`altos = []` y `for x in datos: if x > 50: altos.append(x)`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Listas|Listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Diccionarios|Recorrer diccionarios]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|Bucle for (UT02)]]
- Fuente: teoría de la UD3, §7; ejemplos guiados, §7
