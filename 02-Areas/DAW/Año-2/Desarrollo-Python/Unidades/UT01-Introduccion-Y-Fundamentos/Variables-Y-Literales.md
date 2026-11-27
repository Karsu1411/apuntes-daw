---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "Una variable es un nombre que guarda un valor (nombre = valor); un literal es el valor escrito tal cual en el código (19, \"Lucía\", 1.68, True)"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: cierre de la UD1 y guía «Aprender de los errores del examen UD1»"
aliases: ["Variables (Python)"]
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

# Variables y literales

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

Una **variable** es un **nombre** que guarda un valor; se crea al asignarle algo con `=`. Un **literal** es el **valor escrito tal cual** en el código: `19`, `"Lucía"`, `1.68`, `True`. En `edad = 19`, `edad` es la variable y `19` el literal. Los nombres, claros y en minúsculas con guiones bajos (`edad_usuario` mejor que `x`).

## Sintaxis

| Asignación | Variable | Literal | Tipo |
|---|---|---|---|
| `nombre = "Lucía"` | `nombre` | `"Lucía"` | `str` |
| `edad = 19` | `edad` | `19` | `int` |
| `altura = 1.68` | `altura` | `1.68` | `float` |
| `matriculado = True` | `matriculado` | `True` | `bool` |

## Ejemplo mínimo

```python
nombre = "Lucía"
edad = 19
edad = edad + 1          # se reasigna con el valor nuevo
print(nombre, "tiene", edad, "años")
```
Salida: `Lucía tiene 20 años`.

## Errores encontrados

- Responder con nombres de variables cuando el examen pide **literales** (error repetido en la prueba de la UD1).
- Sin comillas, `Lucía` sería un nombre de variable, no un texto → `NameError`.
- Una errata en el nombre (`totla`) → `NameError: name 'totla' is not defined`.

## Cuándo usarlo frente a alternativas

- Variable para todo valor que se usa más de una vez o que tiene significado; si no debe cambiar, [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Constantes|constante]].

## Preguntas de repaso
Literal;;;Valor escrito directamente en el código, como `19`, `"Lucía"`, `1.68` o `True`.
¿Qué error da usar una variable que no existe, como `totla`?;;`NameError`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Tipos-De-Datos|Tipos de datos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Constantes|Constantes]]
