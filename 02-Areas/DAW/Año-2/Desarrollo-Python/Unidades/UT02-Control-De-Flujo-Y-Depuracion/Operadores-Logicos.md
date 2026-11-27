---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "and, or y not combinan o invierten condiciones: and exige las dos, or basta con una, not invierte"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§2)"
aliases: ["Operadores lógicos (Python)"]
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

# Operadores lógicos

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

`and`, `or` y `not` combinan o invierten condiciones. Sirven para expresar en una sola condición lo que de otro modo pediría varios `if` anidados.

## Sintaxis

| Expresión | Es `True` cuando... |
|---|---|
| `c1 and c2` | las dos son verdaderas |
| `c1 or c2` | al menos una es verdadera |
| `not c` | `c` es falsa |

Prioridad: primero `not`, después `and`, después `or`. Con paréntesis se lee mejor: `(a or b) and c`.

## Ejemplo mínimo

```python
edad = 25
tiene_entrada = True
print(edad >= 18 and tiene_entrada)          # True
dia = "sábado"
print(dia == "sábado" or dia == "domingo")   # True
print(not tiene_entrada)                     # False
nota = 11
print(nota < 0 or nota > 10)                 # True: fuera de rango
```

## Errores encontrados

- `dia == "sábado" or "domingo"` es siempre verdadero: la parte derecha es el texto `"domingo"`, que cuenta como verdadero. Hay que repetir la comparación: `dia == "sábado" or dia == "domingo"`.
- Confundir rango dentro y fuera: **dentro** es `nota >= 0 and nota <= 10`; **fuera** es `nota < 0 or nota > 10`. Con `and` en el caso de fuera no se cumple nunca.
- Mezclar `and` y `or` sin paréntesis y esperar que se evalúen de izquierda a derecha.

## Cuándo usarlo frente a alternativas

- **Frente a anidar `if`:** si las dos condiciones llevan a la misma acción, `and` en un solo `if`; si cada nivel hace algo distinto (mensajes distintos), [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Decisiones-Anidadas|decisiones anidadas]].
- **Frente a comparaciones encadenadas:** para un rango, `0 <= nota <= 10` es más corto que el `and`.

## Preguntas de repaso
¿Qué devuelve `dia == "sábado" or "domingo"` si `dia` vale `"lunes"`?;;`"domingo"`, que cuenta como verdadero: la condición se cumple siempre. Hay que escribir `dia == "sábado" or dia == "domingo"`.
Condición para saber si `nota` está fuera del rango 0–10;;`nota < 0 or nota > 10`
`and` frente a `or`;;`and` es verdadero solo si las dos condiciones lo son; `or`, si lo es al menos una.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Valores-Booleanos-Y-Comparacion|Valores booleanos y comparación]]: las condiciones que se combinan
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Decisiones-Anidadas|Decisiones anidadas]]: la alternativa con varios `if`
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]]: filtrar valores no válidos con `or`
