---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "int() para edades y cantidades, float() para precios y medidas (con punto decimal), str() a texto; int(\"3.99\") da ValueError, \"20\" + 10 da TypeError y \"3.50\" * 4 repite el texto sin avisar"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: cierre de la UD1 y guía «Aprender de los errores del examen UD1»"
aliases: ["int() y float() (Python)"]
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

# Conversión de tipos

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

Convertir es pasar un valor a otro tipo: `int()` para cantidades enteras, `float()` para valores con decimales (con **punto**: `3.99`, no `3,99`) y `str()` para pasar a texto. Lo que llega de `input()` se convierte **antes** de calcular.

## Sintaxis

```python
int("19")        # 19
float("3.99")    # 3.99
str(19)          # '19'
int("3.99")      # ValueError: no es un entero
"20" + 10        # TypeError: texto + número
"3.50" * 4       # '3.503.503.503.50': repite el texto, SIN error
```

## Ejemplo mínimo

```python
precio = input("Precio: ")     # el error más repetido de la prueba
cantidad = 4
print(precio * cantidad)       # con 3.50 muestra 3.503.503.503.50
precio = float(precio)         # el arreglo
print(precio * cantidad)       # 14.0
```

## Errores encontrados

- **Convertir un precio con `int()`** → `ValueError` con `3.99` (error repetido en la prueba). Va `float()`.
- **Creer que `"3.50" * 4` da error:** repite el texto y el programa "funciona" con un resultado absurdo.
- Decimales con coma: `float("3,99")` → `ValueError`.

## Cuándo usarlo frente a alternativas

- `int()` para lo que se cuenta, `float()` para lo que se mide. La moraleja vale para DWES y DWEC: lo que escribe el usuario llega siempre como texto.

## Preguntas de repaso
¿Con qué conviertes una edad y con qué un precio?;;La edad con `int()`; el precio con `float()`.
¿Qué pasa con `"20" + 10`, `int("3.99")` y `"8" * 3`?;;`TypeError`, `ValueError` y `'888'` (multiplicar texto por un entero lo repite, sin error).

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Entrada-Con-Input|Entrada con input()]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Tipos-De-Datos|Tipos de datos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|Tipos de error (UT02)]]
