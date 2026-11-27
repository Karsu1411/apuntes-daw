---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "Variables que se inicializan antes del bucle y se actualizan en cada vuelta: el acumulador suma valores y el contador suma 1"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§12, práctica guiada C) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["Acumuladores y contadores (Python)"]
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

# Acumuladores y contadores

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

Un **acumulador** es una variable que empieza en un valor (normalmente 0) antes del bucle y se actualiza en cada vuelta, como `suma += numero`. Un **contador** es lo mismo sumando 1. Con ellos se calculan totales, medias y cuántos valores cumplen algo, sin guardar los valores.

## Sintaxis

```python
suma = 0              # antes del bucle
contador = 0
for ...:
    suma += valor     # igual que suma = suma + valor
    contador += 1
media = suma / contador   # después del bucle
```

## Ejemplo mínimo

```python
n = 10
suma = 0
pares = 0
for i in range(1, n + 1):
    suma += i
    if i % 2 == 0:
        pares += 1
print("Suma:", suma)       # 55
print("Pares:", pares)     # 5
```

## Errores encontrados

- Inicializar dentro del bucle: vuelve a 0 en cada vuelta y al final solo queda el último valor.
- No inicializar: `NameError: name 'suma' is not defined` en la primera vuelta.
- Calcular la media con el contador a 0 (no hubo ningún valor): `ZeroDivisionError`. Se comprueba antes con `if contador == 0`.
- Máximo: empezarlo en 0 falla si todos los valores son negativos; se empieza en un valor menor que cualquier válido o en el primer valor.

## Cuándo usarlo frente a alternativas

- **Acumulador y contador:** cuando solo hace falta el total, la media o la cantidad.
- **Lista con `sum()` y `len()`:** cuando además hay que guardar los valores para usarlos después (UT03).
- Dentro de un [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|for]] si las vueltas se conocen; dentro de un [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|while]] si se pide hasta un valor de salida.

## Preguntas de repaso
Acumulador;;;Variable que empieza en un valor (normalmente 0) y se actualiza en cada vuelta del bucle, como `suma += numero`.
Contador;;;Variable que empieza en 0 y suma 1 cada vez que pasa algo, como `aprobados += 1`.
¿Por qué un acumulador se inicializa fuera del bucle?;;Porque dentro vuelve a su valor inicial en cada vuelta y al final solo queda el último valor.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|Bucle for]] y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while]]: los bucles donde se actualizan
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]]: ignorar valores antes de acumularlos
