---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "while repite su bloque mientras la condición sea verdadera; para un número de vueltas desconocido, y necesita algo dentro que la haga falsa"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§7) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["Bucle while (Python)"]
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

# Bucle while

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

`while` repite su bloque **mientras** la condición sea verdadera. Se usa cuando no se sabe de antemano cuántas vueltas hacen falta (validar una entrada, pedir una clave), y necesita que algo dentro del bucle acabe haciendo falsa la condición.

## Sintaxis

```python
valor inicial
while condición:
    bloque
    cambio que acerca la condición a False
```

Variante "repetir hasta un valor de salida":

```python
while True:
    texto = input("Escribe 'fin' para salir: ")
    if texto == "fin":
        break
```

## Ejemplo mínimo

```python
contador = 5
while contador > 0:
    print(contador)
    contador -= 1          # sin esto, bucle infinito
print("¡Despegue!")
```

## Errores encontrados

- No cambiar la variable de la condición → **bucle infinito**. En Thonny se para con el botón rojo *Stop* (`Ctrl+F2`); en la terminal, `Ctrl+C`.
- Cambiarla en el sentido contrario (`contador += 1` con `while contador > 0`): también infinito.
- Condición falsa desde el principio: el bucle no se ejecuta ni una vez (por ejemplo, `edad = 0` antes de `while edad < 0`).
- Equivocarse en la frontera (`>` frente a `>=`): una vuelta de más o de menos.

## Cuándo usarlo frente a alternativas

- **`while` frente a [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|for]]:** `while` cuando el número de vueltas depende de una condición; `for` cuando se sabe cuántas vueltas o qué valores recorrer.
- **`while condición` frente a `while True` + [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]]:** si la salida se puede escribir en la cabecera, en la cabecera; `while True` cuando la salida se decide dentro (un valor centinela como `fin`).
- Para pedir un dato hasta que sea válido: el patrón [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|validar entrada]].

## Preguntas de repaso
¿Qué tres partes necesita un `while` para terminar bien?;;Valor inicial, condición y un cambio dentro del bucle que acabe haciendo falsa la condición.
¿Qué pasa si dentro de un `while` nunca cambia la variable de la condición?;;Bucle infinito. En Thonny se para con el botón rojo Stop.
¿Cuándo se usa `while True` con `break`?;;Cuando la salida se decide dentro del bucle, por ejemplo al escribir `fin`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|Bucle for]]: la alternativa con vueltas conocidas
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]] y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]]: cambiar el curso del bucle
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|Acumuladores y contadores]]: lo que se calcula en cada vuelta
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|Validar entrada]]: el patrón más común con `while`
