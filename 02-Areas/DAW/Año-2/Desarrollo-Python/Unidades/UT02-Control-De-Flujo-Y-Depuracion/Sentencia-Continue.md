---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "continue salta el resto de la vuelta actual y pasa a la siguiente; el bucle no termina"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§9) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["continue (Python)"]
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

# continue

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

`continue` salta el resto de la vuelta actual y pasa a la siguiente; el bucle no termina. Sirve para ignorar valores que no interesan sin meter el resto del bloque dentro de un `if`.

## Sintaxis

```python
for ... / while ...:
    if condición_para_ignorar:
        continue      # vuelve a la cabecera del bucle
    ...               # solo se ejecuta si no se ignoró
```

## Ejemplo mínimo

```python
for n in range(1, 11):
    if n % 2 == 0:
        continue          # los pares se saltan
    print(n)              # 1, 3, 5, 7, 9
```

## Errores encontrados

- En un `while`, poner `continue` **antes** del cambio de la variable: esa vuelta no avanza y el bucle es infinito.

```python
i = 0
while i < 5:
    if i == 2:
        continue      # i se queda en 2 para siempre
    i += 1
```

- `continue` fuera de un bucle → `SyntaxError: 'continue' not properly in loop`.
- Usarlo cuando un `if / else` corto se lee mejor.

## Cuándo usarlo frente a alternativas

- **`continue`:** para descartar al principio de la vuelta lo que no vale (entradas no numéricas, fuera de rango), como en el ejercicio 3 de la unidad.
- **`if` sin `continue`:** cuando lo que se ejecuta para los valores válidos es corto.
- **Frente a [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]]:** `continue` sigue con el bucle; `break` lo termina.

## Preguntas de repaso
¿Qué hace `continue` dentro de un bucle?;;Salta el resto de la vuelta actual y pasa a la siguiente; el bucle no termina.
En un `while` con `continue`, ¿dónde va el cambio de la variable de la condición?;;Antes del `continue`; si no, esa vuelta no avanza y el bucle es infinito.
Muestra solo los impares del 1 al 10 usando `continue`
?
```python
for n in range(1, 11):
    if n % 2 == 0:
        continue
    print(n)
```

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]]: la otra sentencia de salto
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Try-Except|try / except]]: `continue` en el `except` para pedir otra vez
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|Acumuladores y contadores]]: ignorar valores antes de acumular
