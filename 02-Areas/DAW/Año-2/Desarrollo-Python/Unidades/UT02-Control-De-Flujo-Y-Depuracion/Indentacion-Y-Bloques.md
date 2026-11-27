---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "Python sabe qué instrucciones pertenecen a una estructura por la sangría: cabecera con dos puntos y bloque a 4 espacios"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§3) y Taller 1 (if, elif y else)"
aliases: ["Indentación y bloques (Python)"]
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

# Indentación y bloques

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

Python sabe qué instrucciones pertenecen a un `if`, `while` o `for` por la **sangría**, no por llaves. La cabecera termina en `:` y su bloque va 4 espacios más a la derecha; el bloque termina al volver a la columna anterior.

## Sintaxis

```text
cabecera:
    instrucción del bloque
    instrucción del bloque
instrucción de fuera del bloque
```

Un bloque que se quiere dejar vacío a propósito lleva `pass`.

## Ejemplo mínimo

```python
temperatura = 30
if temperatura > 25:
    print("Hace calor")     # dentro del if
    print("Bebe agua")      # dentro del if
print("Fin")                # fuera: se ejecuta siempre
```

## Errores encontrados

- Olvidar los `:` de la cabecera → `SyntaxError: expected ':'`.
- Bloque sin sangría → `IndentationError: expected an indented block`.
- Sangría de más en una línea que no abre bloque → `IndentationError: unexpected indent`.
- Una línea que debía ir **fuera** del bloque, sangrada: no da error, pero solo se ejecuta a veces (error lógico, ver [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|tipos de error]]).

## Cuándo usarlo frente a alternativas

- No hay alternativa en Python: la sangría es la sintaxis. En JavaScript ([[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 de DWEC]]) los bloques van entre llaves y la sangría es solo estilo.
- En Thonny, la tecla Tab inserta 4 espacios; no mezclar tabuladores y espacios (`TabError`).

## Preguntas de repaso
¿Qué dos cosas obligatorias lleva un `if` en Python además de la condición?;;Los dos puntos `:` al final y el bloque indentado debajo.
¿Qué error da un `if` sin ninguna línea sangrada debajo?;;`IndentationError: expected an indented block`.
¿Cómo se deja un bloque vacío a propósito?;;Con la instrucción `pass`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-If-Else|if y else]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while]] y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|Bucle for]]: las estructuras que abren bloque
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|Tipos de error]]: errores de sintaxis por sangría
