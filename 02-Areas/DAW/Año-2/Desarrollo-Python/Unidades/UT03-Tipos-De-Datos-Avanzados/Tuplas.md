---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "Una tupla (( )) es una secuencia ordenada e inmutable: se consulta y se recorre como una lista, pero no se puede cambiar; para datos fijos como coordenadas o una resolución"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§8) y «Ejemplos guiados · UD3 · RA4» (§8)"
aliases: ["Tuplas (Python)"]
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

# Tuplas

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Una **tupla** (`tuple`) es como una lista pero **inmutable**: ordenada, se consulta por índice, se recorre con `for` y admite `len()` e `in`, pero no se puede modificar después de crearla. Se escribe entre paréntesis. Se usa cuando los valores **no deben cambiar**: coordenadas, una resolución, un color RGB.

## Sintaxis

```python
coordenada = (40.4, -3.7)
coordenada[0]          # 40.4
ancho, alto = (1920, 1080)   # desempaquetar
una = (5,)             # tupla de un elemento: lleva coma
```

## Ejemplo mínimo

```python
resolucion = (1920, 1080)
ancho, alto = resolucion
print("Píxeles:", ancho * alto)
print("Proporción:", round(ancho / alto, 2))
```
Salida: `Píxeles: 2073600` y `Proporción: 1.78`.

## Errores encontrados

- `coordenada[0] = 41` → `TypeError: 'tuple' object does not support item assignment`.
- `(5)` no es una tupla, es el número 5 entre paréntesis: la de un elemento es `(5,)`.

## Cuándo usarlo frente a alternativas

- **Tupla** si los datos no deben cambiar (y así se protege de cambios por error); **lista** si van a crecer o cambiar.

## Preguntas de repaso
Diferencia entre lista y tupla;;La lista (`[ ]`) es mutable; la tupla (`( )`) es inmutable: se consulta y recorre igual, pero no se puede cambiar.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Listas|Listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Mutable-E-Inmutable|Mutable e inmutable]]
- Fuente: teoría de la UD3, §8; ejemplos guiados, §8
