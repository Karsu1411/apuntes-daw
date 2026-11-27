---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "break termina el bucle en el momento y el programa sigue con la primera instrucción después de él"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§9) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["break (Python)"]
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

# break

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

`break` termina el bucle (`for` o `while`) en el momento, y el programa sigue con la primera instrucción después de él. Sirve para salir antes cuando ya se ha conseguido lo que se buscaba.

## Sintaxis

```python
for ... / while ...:
    ...
    if condición_de_salida:
        break         # sale del bucle
    ...               # no se ejecuta en la vuelta del break
```

## Ejemplo mínimo

```python
for n in range(51, 100):
    if n % 7 == 0:
        print("Primer múltiplo de 7 mayor que 50:", n)   # 56
        break
```

## Errores encontrados

- `break` fuera de un bucle → `SyntaxError: 'break' outside loop`.
- En bucles anidados, `break` solo sale del bucle **interior**, el que lo contiene.
- Usarlo para arreglar un bucle mal pensado: si la salida se puede escribir en la condición del `while`, va ahí.
- No saber, después del bucle, si se salió por `break` o porque se acabaron las vueltas: se usa una variable *bandera* (`acertado = True` antes del `break`), como en el ejercicio 2 de la unidad.

## Cuándo usarlo frente a alternativas

- **`break` frente a la condición del [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|while]]:** la condición si la salida se conoce al empezar la vuelta; `break` con `while True` o cuando la salida aparece a mitad del bloque.
- **`break` frente a [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]]:** `break` termina todo el bucle; `continue` solo la vuelta actual.

## Preguntas de repaso
`break` frente a `continue`;;`break` termina todo el bucle; `continue` salta solo el resto de la vuelta actual.
¿De qué bucle sale un `break` que está dentro de dos bucles anidados?;;Solo del interior, el que lo contiene directamente.
¿Cómo se sabe después de un `for` si se salió con `break`?;;Con una variable bandera que se pone a `True` justo antes del `break`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]]: la otra sentencia de salto
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while]]: `while True` con `break`
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|Validar entrada]]: salir cuando el dato es válido
