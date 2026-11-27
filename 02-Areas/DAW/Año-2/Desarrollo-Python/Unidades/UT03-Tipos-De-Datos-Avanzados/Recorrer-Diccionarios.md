---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "for clave in dic recorre las claves; for clave, valor in dic.items() recorre los pares; values() da solo los valores"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§10) y «Ejemplos guiados · UD3 · RA4» (§10)"
aliases: ["items() (Python)"]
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

# Recorrer diccionarios

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Un `for` sobre un diccionario recorre sus **claves**. Para tener clave y valor a la vez se usa **`items()`**, que da los pares y se desempaquetan en dos variables. `values()` da solo los valores (por ejemplo, para sumarlos).

## Sintaxis

```python
equipo = {"nombre": "PC-01", "ram": 16, "sistema": "Linux"}
for clave in equipo:                  # claves
    print(clave)
for clave, valor in equipo.items():   # pares
    print(clave, ":", valor)
sum({"a": 2, "b": 3}.values())        # 5
```

## Ejemplo mínimo

```python
servicios = {"web": "activo", "correo": "caido", "dns": "activo"}
caidos = 0
for nombre, estado in servicios.items():
    if estado != "activo":
        print("Revisar:", nombre)
        caidos = caidos + 1
print(caidos, "de", len(servicios), "caídos")
```
Salida: `Revisar: correo` y `1 de 3 caídos`.

## Errores encontrados

- `for clave, valor in equipo:` sin `.items()` → `ValueError: too many values to unpack` (o similar): sin `items()` solo llegan las claves.
- Añadir o borrar claves mientras se recorre → `RuntimeError: dictionary changed size during iteration`.

## Cuándo usarlo frente a alternativas

- `items()` cuando hacen falta los dos; `values()` para operar con los valores; recorrer las claves para comprobar cuáles hay.

## Preguntas de repaso
Escribe un `for` que muestre cada clave y su valor de `dic`;;`for clave, valor in dic.items(): print(clave, valor)`

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|Diccionarios]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Colecciones|Recorrer colecciones]]
- Fuente: teoría de la UD3, §10; ejemplos guiados, §10
