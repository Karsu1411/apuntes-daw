---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "Una condición vale True o False; los operadores de comparación (==, !=, <, >, <=, >=) la construyen"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§2) y Taller 1 (if, elif y else)"
aliases: ["Valores booleanos y comparación (Python)"]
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

# Valores booleanos y comparación

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

Una **condición** es una expresión que vale `True` o `False` (tipo `bool`). Los operadores de comparación la construyen a partir de dos valores, y es lo que evalúan `if` y `while` para decidir.

## Sintaxis

| Operador | Significado | Ejemplo | Resultado |
|---|---|---|---|
| `==` | igual | `5 == 5` | `True` |
| `!=` | distinto | `5 != 3` | `True` |
| `<` `>` | menor, mayor | `2 > 7` | `False` |
| `<=` `>=` | menor o igual, mayor o igual | `18 >= 18` | `True` |

`=` asigna; `==` compara. El resultado de una comparación se puede guardar en una variable (`es_mayor = edad >= 18`).

## Ejemplo mínimo

```python
edad = 20
print(edad >= 18)              # True
print("python" == "Python")    # False: el texto se compara exacto
numero = 7
print(numero % 2 == 0)         # False: 7 es impar
es_mayor = edad >= 18
print(type(es_mayor))          # <class 'bool'>
```

## Errores encontrados

- `=` en lugar de `==` dentro de un `if` → `SyntaxError` (Python lo detecta porque una asignación no es una condición).
- Comparar el texto de `input()` con un número sin convertirlo: `"20" >= 18` → `TypeError: '>=' not supported between instances of 'str' and 'int'`.
- Comparar números guardados como texto: `"10" < "9"` es `True`, porque compara carácter a carácter. Se convierte antes con `int()` o `float()`.
- Mayúsculas: `"Sí" == "sí"` es `False`.

## Cuándo usarlo frente a alternativas

- **Comparación frente a operadores lógicos:** una comparación responde una pregunta; para combinar varias, [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Operadores-Logicos|operadores lógicos]]. Para un rango, Python permite encadenar: `0 <= nota <= 10` equivale a `nota >= 0 and nota <= 10`.
- **`==` frente a `is`:** para comparar valores, siempre `==`. `is` comprueba si son el mismo objeto (solo se usa con `None`: `x is None`).

## Preguntas de repaso
¿Qué diferencia hay entre `=` y `==`?;;`=` asigna un valor a una variable; `==` compara dos valores y devuelve `True` o `False`.
Escribe la condición que comprueba si `n` es par;;`n % 2 == 0`
¿Qué devuelve `"10" < "9"` y por qué?;;`True`: con texto compara carácter a carácter, y "1" va antes que "9". Hay que convertir a número antes de comparar.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Operadores-Logicos|Operadores lógicos]]: combinar condiciones
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-If-Else|if y else]] y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while]]: donde se usan las condiciones
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]: operadores aritméticos y conversiones
