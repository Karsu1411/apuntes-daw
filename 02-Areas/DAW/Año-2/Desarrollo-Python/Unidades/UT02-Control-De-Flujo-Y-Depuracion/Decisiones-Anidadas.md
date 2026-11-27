---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "Un if dentro del bloque de otro: la segunda pregunta solo se hace si la primera fue verdadera; si no aporta, se simplifica con and/or"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§6)"
aliases: ["Decisiones anidadas (Python)"]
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

# Decisiones anidadas

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

Un `if` dentro del bloque de otro: la segunda pregunta solo se hace si la primera fue verdadera. Tiene sentido cuando cada nivel hace algo distinto; si no, se simplifica con `and` / `or`.

## Sintaxis

```python
if c1:
    if c2:
        ...          # c1 y c2 verdaderas
    else:
        ...          # c1 verdadera, c2 falsa
else:
    ...              # c1 falsa (c2 no se comprueba)
```

Cada `else` pertenece al `if` que está en su misma columna.

## Ejemplo mínimo

```python
usuario = "admin"
clave = "1234"
if usuario == "admin":
    if clave == "1234":
        print("Acceso permitido")
    else:
        print("Clave incorrecta")
else:
    print("Usuario desconocido")
```

## Errores encontrados

- Sangrar mal un `else`: pasa a pertenecer al otro `if` y el programa responde a la pregunta equivocada.
- Más de dos o tres niveles: el código se vuelve difícil de leer; suele haber una forma con `and`, `or` o `elif`.
- Anidar cuando ambos niveles llevan a la misma acción: `if a:` / `if b:` / `print("ok")` es `if a and b: print("ok")`.

## Cuándo usarlo frente a alternativas

- **Anidar:** cuando cada nivel da una respuesta distinta (usuario desconocido frente a clave incorrecta).
- **[[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Operadores-Logicos|`and` / `or`]]:** cuando solo importa si se cumplen todas (o alguna), con una sola respuesta.
- **[[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]]:** cuando las condiciones son casos excluyentes de la misma variable.

## Preguntas de repaso
¿Cuándo se comprueba un `if` anidado?;;Solo si la condición del `if` exterior fue verdadera.
Dos `if` anidados sin `else` que acaban en el mismo `print`, ¿cómo se simplifican?;;En un solo `if` con `and`: `if a and b:`.
¿A qué `if` pertenece un `else`?;;Al que está en su misma columna de sangría.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-If-Else|if y else]]: la estructura que se anida
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Operadores-Logicos|Operadores lógicos]] y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]]: las alternativas
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Indentacion-Y-Bloques|Indentación y bloques]]: la sangría decide a qué `if` pertenece cada bloque
