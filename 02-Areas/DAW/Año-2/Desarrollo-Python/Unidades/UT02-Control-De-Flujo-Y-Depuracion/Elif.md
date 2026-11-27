---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "elif añade caminos entre if y else; se comprueba de arriba abajo y solo se ejecuta el primero verdadero, así que el orden importa"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§5) y Taller 1 (if, elif y else)"
aliases: ["elif (Python)"]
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

# elif

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

`elif` añade caminos intermedios entre `if` y `else`. Python comprueba las condiciones de arriba abajo y ejecuta **solo la primera verdadera**: el orden de las condiciones importa.

## Sintaxis

```python
if c1:
    ...
elif c2:        # solo se comprueba si c1 fue False
    ...
elif c3:        # solo si c1 y c2 fueron False
    ...
else:           # si ninguna fue True (opcional)
    ...
```

## Ejemplo mínimo

```python
nota = 6.5
if nota < 0 or nota > 10:   # primero se filtra lo no válido
    print("Nota no válida")
elif nota < 5:
    print("Suspenso")
elif nota < 7:              # aquí ya se sabe que nota >= 5
    print("Aprobado")
elif nota < 9:
    print("Notable")
else:
    print("Sobresaliente")
```

## Errores encontrados

- Orden equivocado: con `if nota >= 5: ... elif nota >= 9: ...` el sobresaliente no llega nunca, porque 9 ya cumple `>= 5`.
- Varios `if` en lugar de `elif`: se ejecutan todos los que se cumplan (una nota de 3 imprimiría "Suspenso", "Aprobado"... según las condiciones).
- Repetir lo ya descartado (`elif nota >= 5 and nota < 7`): no es un error, pero sobra.
- No filtrar primero los valores no válidos: una nota de 11 saldría "Sobresaliente".

## Cuándo usarlo frente a alternativas

- **`elif` frente a varios `if`:** `elif` cuando los casos se excluyen (una nota solo tiene una calificación); varios `if` cuando son independientes (avisar de varias cosas a la vez).
- **`elif` frente a [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Decisiones-Anidadas|anidar]]:** si todas las condiciones son sobre la misma variable, `elif`; anidar cuando la segunda pregunta solo tiene sentido si la primera se cumplió.
- Python 3.10 tiene `match` para comparar un valor con casos fijos; no está en el temario y `elif` cubre lo mismo.

## Preguntas de repaso
En un `if / elif / else`, ¿cuántos bloques se ejecutan?;;Uno solo: el de la primera condición verdadera, o el `else` si ninguna lo es.
¿Por qué después de `if nota < 5` basta con `elif nota < 7` para el aprobado?;;Porque al llegar al `elif` ya se sabe que la primera condición fue falsa, es decir, que la nota es 5 o más.
En una cadena `if / elif`, ¿dónde se filtran los valores no válidos?;;Primero, en el `if` inicial, para que las demás condiciones ya trabajen con valores correctos.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-If-Else|if y else]]: dos caminos
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Operadores-Logicos|Operadores lógicos]]: el filtro con `or`
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Decisiones-Anidadas|Decisiones anidadas]]: la alternativa cuando las preguntas dependen unas de otras
