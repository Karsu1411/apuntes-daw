---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "+, -, *, / (división con decimales), // (división entera, hacia abajo), % (resto) y ** (potencia); int(a / b) no es lo mismo que a // b con negativos"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: cierre de la UD1 y guía «Aprender de los errores del examen UD1»"
aliases: ["Operadores aritméticos (Python)"]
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

# Operadores aritméticos

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

Python tiene `+`, `-`, `*`, **`/`** (división normal, siempre da `float`), **`//`** (división entera, redondea hacia abajo), **`%`** (resto de la división) y **`**`** (potencia). La pareja `//` y `%` saca la parte entera y lo que sobra (horas y minutos, cambio de monedas).

## Sintaxis

| Con `a = 18` y `b = 5` | Resultado | Qué hace |
|---|---|---|
| `a / b` | `3.6` | División normal |
| `a // b` | `3` | División entera (de suelo) |
| `a % b` | `3` | Resto |
| `a ** b` | `1889568` | Potencia |

## Ejemplo mínimo

```python
total = 3725
horas = total // 3600
minutos = total % 3600 // 60
segundos = total % 60
print(horas, "h", minutos, "min", segundos, "s")
print(int(-18 / 5), -18 // 5)
```
Salida: `1 h 2 min 5 s` y `-3 -4`.

## Errores encontrados

- Usar `round(a / b)` o `int(a / b)` en vez de `//` para la división entera (error repetido en la prueba). `int()` corta hacia cero y en negativos no coincide: `int(-18 / 5)` da -3 y `-18 // 5` da -4.
- Esperar un entero de `/`: `10 / 2` da `5.0`.

## Cuándo usarlo frente a alternativas

- `//` y `%` para repartir en unidades enteras; `/` para medias y precios; `%` también para saber si un número es par (`n % 2 == 0`).

## Preguntas de repaso
¿Qué dan `18 / 5`, `18 // 5` y `18 % 5`?;;`3.6`, `3` y `3`.
¿Por qué no usar `int(a / b)` como división entera?;;Porque corta hacia cero y en negativos no coincide con `//`: `int(-18 / 5)` da -3 y `-18 // 5` da -4.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Tipos-De-Datos|Tipos de datos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Constantes|Constantes]]
