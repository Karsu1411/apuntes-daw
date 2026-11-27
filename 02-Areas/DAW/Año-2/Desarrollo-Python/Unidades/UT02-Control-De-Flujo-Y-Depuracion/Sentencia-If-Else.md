---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "if ejecuta un bloque solo si la condición es verdadera; con else hay siempre uno de dos caminos, nunca los dos"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§1, §3 y §4) y Taller 1 (if, elif y else)"
aliases: ["if y else (Python)"]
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

# if y else

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

Una **estructura de control** cambia el orden normal (de arriba abajo) en que se ejecutan las instrucciones. `if` ejecuta su bloque solo si la condición es verdadera; con `else`, el programa toma siempre uno de dos caminos, nunca los dos.

## Sintaxis

```python
if condición:
    bloque si es True
else:                 # sin condición
    bloque si es False
```

## Ejemplo mínimo

```python
numero = 7
if numero > 0:
    print("Positivo")
if numero % 2 == 0:
    tipo = "par"
else:
    tipo = "impar"
print(numero, "es", tipo)   # 7 es impar
```

## Errores encontrados

- Poner condición al `else` (`else numero < 0:`) → `SyntaxError`. Si hace falta otra condición, es un [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]].
- Asignar una variable solo dentro del `if` y usarla después: cuando la condición es falsa, `NameError: name 'tipo' is not defined`. Tiene que recibir valor en **todos** los caminos.
- Dos `if` seguidos donde iba un `if / else`: pueden ejecutarse los dos o ninguno.

## Cuándo usarlo frente a alternativas

- **`if` solo:** una acción opcional (avisar si algo pasa).
- **`if / else`:** exactamente dos caminos excluyentes.
- **Más de dos caminos:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]], no varios `if`.
- **Solo para elegir un valor:** existe la forma corta `tipo = "par" if n % 2 == 0 else "impar"` (no está en el temario; útil cuando ya se domina la larga).

## Preguntas de repaso
¿Qué es una estructura de control?;;Una instrucción que cambia el orden normal de ejecución: decide, repite o salta.
En un `if / else`, ¿cuántos bloques se ejecutan?;;Siempre uno: el del `if` si la condición es verdadera, el del `else` si no. Nunca los dos.
Si una variable se asigna dentro de un `if / else`, ¿qué hace falta para usarla después?;;Que reciba valor en todos los caminos; si no, da `NameError` cuando el programa no pasa por la asignación.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Valores-Booleanos-Y-Comparacion|Valores booleanos y comparación]]: la condición
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]]: más de dos caminos
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Decisiones-Anidadas|Decisiones anidadas]]: un `if` dentro de otro
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Indentacion-Y-Bloques|Indentación y bloques]]: cómo se marca el bloque
