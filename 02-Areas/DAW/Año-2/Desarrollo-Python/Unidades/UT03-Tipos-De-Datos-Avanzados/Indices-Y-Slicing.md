---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "El primer índice es 0 y los negativos cuentan desde el final (-1 es el último); [inicio:fin] saca una parte sin incluir fin, y sirve igual en cadenas, listas y tuplas"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§3) y «Ejemplos guiados · UD3 · RA4» (§3)"
aliases: ["Slicing (Python)"]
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

# Índices y slicing

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Un **índice** es la posición de un elemento en una secuencia: el primero es **0** y los **negativos** cuentan desde el final (`-1` es el último). El **slicing** `[inicio:fin]` saca una parte, **sin incluir** `fin`; si se omite `inicio` empieza en 0, y si se omite `fin` llega al final. Vale para cadenas, listas y tuplas.

## Sintaxis

```python
s = "Python"     # P=0 y=1 t=2 h=3 o=4 n=5
s[0]     # 'P'
s[-1]    # 'n'
s[0:3]   # 'Pyt'  (0, 1 y 2)
s[2:]    # 'thon'
s[:4]    # 'Pyth'
```

## Ejemplo mínimo

```python
archivo = "informe_final.pdf"
punto = archivo.index(".")
print(archivo[:punto])      # informe_final
print(archivo[punto + 1:])  # pdf
```
Cómo verificarlo: cambia el nombre por `foto.jpeg` y sigue funcionando.

## Errores encontrados

- `s[6]` en una cadena de 6 caracteres → `IndexError: string index out of range`: el último índice es `len(s) - 1`.
- Esperar que `[1:3]` incluya el 3: llega hasta el 2.
- En un slicing fuera de rango no hay error: `s[2:100]` devuelve hasta el final.

## Cuándo usarlo frente a alternativas

- Índice para un elemento; slicing para un trozo. Para separar por un carácter, mejor [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodos-De-Cadenas|split()]].

## Preguntas de repaso
Con `texto = "DAW2"`, ¿qué dan `texto[0]`, `texto[-1]` y `texto[1:3]`?;;`'D'`, `'2'` y `'AW'` (el final del slicing no se incluye).
¿Qué error da acceder a `s[len(s)]`?;;`IndexError`: el último índice válido es `len(s) - 1`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Cadenas|Cadenas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Listas|Listas]]
- Fuente: teoría de la UD3, §3; ejemplos guiados, §3
