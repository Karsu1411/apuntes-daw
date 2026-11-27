---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "try ejecuta código que puede fallar; si una línea lanza una excepción, el resto del try se salta y se ejecuta el except de ese tipo"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§10) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["try / except (Python)"]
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

# try / except

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

`try` ejecuta código que puede fallar; si una línea lanza una excepción, el resto del bloque `try` se salta y se ejecuta el `except` de ese tipo de error. Es para errores **previsibles** (el usuario escribe texto donde va un número), no para tapar errores de programación.

## Sintaxis

```python
try:
    código que puede fallar
except TipoDeError:
    qué hacer si falla así
except OtroTipo:
    qué hacer si falla de otra forma
```

| Excepción | Cuándo salta | Ejemplo |
|---|---|---|
| `ValueError` | Conversión imposible | `int("hola")`, `float("abc")` |
| `ZeroDivisionError` | Dividir entre cero | `10 / 0` |

## Ejemplo mínimo

```python
textos = ["10", "hola", "0"]   # tres entradas de prueba
for texto in textos:
    try:
        n = int(texto)
        print("100 /", n, "=", 100 / n)
    except ValueError:
        print(f"'{texto}' no es un número entero")
    except ZeroDivisionError:
        print("No se puede dividir entre cero")
```

## Errores encontrados

- `except:` sin tipo: captura también los errores de programación (`NameError` por una variable mal escrita) y los esconde.
- Un `try` enorme: no se sabe qué línea falló. Dentro, solo lo que puede fallar.
- Usar después una variable que se asignaba en la línea que falló: no tiene valor.
- Capturar el tipo equivocado (`except ZeroDivisionError` cuando lo que falla es `int("hola")`): el programa se detiene igual.

## Cuándo usarlo frente a alternativas

- **`try` frente a `if`:** si se puede comprobar antes de forma sencilla (`if b != 0:` antes de dividir), las dos valen; para saber si un texto es un número, `try` con `int()` es lo más fiable (`texto.isdigit()` no acepta negativos ni decimales).
- Para repetir la pregunta cuando falla: combinado con `while`, el patrón [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|validar entrada]].

## Preguntas de repaso
¿Qué excepción lanza `int("hola")` y cuál `10 / 0`?;;`ValueError` y `ZeroDivisionError`.
Escribe el esqueleto para leer un entero sin que el programa se detenga si escriben texto
?
```python
try:
    n = int(input("Número: "))
except ValueError:
    print("Debes escribir un número entero")
```

Si falla la segunda línea de un `try` de cuatro, ¿se ejecutan la tercera y la cuarta?;;No: se salta directamente al `except` del tipo de error.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|Validar entrada]]: `try` dentro de un `while`
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|Tipos de error]]: los errores de ejecución que se capturan
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]]: pasar a la siguiente vuelta tras un error
