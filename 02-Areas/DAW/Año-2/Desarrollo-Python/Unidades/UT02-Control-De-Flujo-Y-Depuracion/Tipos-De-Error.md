---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "Tres tipos de error: de sintaxis (no se ejecuta nada), de ejecución (excepción al llegar a la línea) y lógico (sin mensaje, resultado incorrecto)"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§11) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["Tipos de error (Python)"]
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

# Tipos de error

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

Hay tres tipos de error. Saber de cuál se trata dice dónde buscarlo: los de sintaxis y ejecución los señala Python; el lógico solo se encuentra probando y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Depuracion-En-Thonny|depurando]].

## Sintaxis

| Tipo | Qué pasa | Cómo se reconoce | Ejemplo |
|---|---|---|---|
| Sintaxis | Python no puede ni leer el código; no se ejecuta nada | `SyntaxError` o `IndentationError` al pulsar ejecutar | Falta `:` tras un `if` |
| Ejecución | Falla al llegar a esa línea | `Traceback` con el número de línea y el tipo (`ValueError`...) | `int("hola")` |
| Lógico | Funciona, pero el resultado es incorrecto | Ningún mensaje: el resultado no es el esperado | Sumar de 2 en 2 en vez de 1 en 1 |

## Ejemplo mínimo

```python
# Quiere sumar del 1 al 5 (debería dar 15)
suma = 0
for i in range(1, 5):     # error lógico: range no incluye el 5
    suma += i
print(suma)               # 10
```

## Errores encontrados

- Leer solo la última línea del `Traceback` y no mirar el número de línea que indica.
- Buscar el error de sintaxis solo en la línea señalada: a veces está en la anterior (un paréntesis sin cerrar).
- Dar por bueno un programa porque "no da error": los errores lógicos no avisan. Se prueba con valores límite (justo en la frontera de cada condición).

## Cuándo usarlo frente a alternativas

- **Sintaxis:** leer el mensaje y corregir; no hay otra opción.
- **Ejecución:** si es previsible (entrada del usuario), [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Try-Except|try / except]]; si es un fallo del programa, corregir el código, no capturarlo.
- **Lógico:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Depuracion-En-Thonny|depuración paso a paso]] y pruebas con valores límite.

## Preguntas de repaso
Error de sintaxis, de ejecución y lógico: un ejemplo de cada;;Sintaxis: falta `:` tras el `if`. Ejecución: `int("hola")`. Lógico: el programa funciona pero suma de 2 en 2 en vez de 1 en 1.
¿Qué tipo de error no da ningún mensaje?;;El lógico: el programa termina, pero el resultado es incorrecto.
Ante un `Traceback`, ¿qué se mira primero?;;La última línea (tipo de error y mensaje) y el número de línea que señala.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Depuracion-En-Thonny|Depuración en Thonny]]: encontrar errores lógicos
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Try-Except|try / except]]: gestionar errores de ejecución previsibles
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Indentacion-Y-Bloques|Indentación y bloques]]: errores de sintaxis por sangría
