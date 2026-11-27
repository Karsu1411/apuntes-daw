---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "Listas y diccionarios son mutables (se cambian en el sitio); cadenas y tuplas son inmutables (cualquier cambio crea otro objeto)"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§6, 8 y 15) y «Ejemplos guiados · UD3 · RA4» (§6, 8 y 15)"
aliases: ["Mutabilidad (Python)"]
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

# Mutable e inmutable

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Un objeto **mutable** se puede cambiar después de crearlo: **listas** y **diccionarios**. Uno **inmutable**, no: **cadenas** y **tuplas** (y los números); cualquier "cambio" crea un objeto nuevo. Por eso los métodos de las listas (`append`, `sort`) no devuelven nada y los de las cadenas (`upper`, `replace`) devuelven una cadena nueva.

## Sintaxis

```python
notas = [5, 7]; notas[0] = 6        # vale: lista mutable
texto = "hola"; texto = texto.upper()  # se crea otra cadena y se reasigna
```

## Ejemplo mínimo

```python
a = [1, 2]
b = a              # b y a son LA MISMA lista
b.append(3)
print(a)           # [1, 2, 3]
c = a.copy()       # copia independiente
c.append(4)
print(a, c)        # [1, 2, 3] [1, 2, 3, 4]
```

## Errores encontrados

- `b = a` con listas no copia: los dos nombres apuntan a la misma lista y un cambio se ve en los dos. Para copiar, `a.copy()` o `a[:]`.

## Cuándo usarlo frente a alternativas

- Inmutable (tupla) para datos que deben quedarse fijos; mutable (lista, diccionario) para los que cambian.

## Preguntas de repaso
¿Qué tipos son mutables y cuáles inmutables?;;Mutables: listas y diccionarios. Inmutables: cadenas, tuplas y números.
Tras `b = a` y `b.append(3)` con listas, ¿cambia `a`?;;Sí: `b = a` no copia, los dos nombres son la misma lista. Para copiar, `a.copy()`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Modificar-Listas|Modificar listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Tuplas|Tuplas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Cadenas|Cadenas]]
- Fuente: teoría de la UD3, §6 y §8 y §15; ejemplos guiados, §6 y §8
