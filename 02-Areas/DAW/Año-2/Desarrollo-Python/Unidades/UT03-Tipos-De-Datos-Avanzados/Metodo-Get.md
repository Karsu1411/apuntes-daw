---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "dic.get(clave) devuelve el valor o None si la clave no existe, sin KeyError; dic.get(clave, defecto) devuelve un valor por defecto"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§9) y «Ejemplos guiados · UD3 · RA4» (§9)"
aliases: ["dict.get (Python)"]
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

# Método get() de los diccionarios

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

`get()` consulta una clave **sin provocar `KeyError`** si no existe: devuelve `None` o, si se le pasa un segundo argumento, ese **valor por defecto**.

## Sintaxis

```python
equipo = {"nombre": "PC-01", "ram": 16}
equipo.get("ram")          # 16
equipo.get("disco")        # None
equipo.get("disco", 0)     # 0
```

## Ejemplo mínimo

```python
stock = {"teclado": 4, "raton": 0}
for producto in ["teclado", "monitor"]:
    print(producto, stock.get(producto, "no está en el catálogo"))
```
Salida: `teclado 4` y `monitor no está en el catálogo`.

## Errores encontrados

- Confundir "no existe" con "vale 0": `get("raton")` da 0 y `get("monitor")` da `None`; si importa la diferencia, se usa `in`.

## Cuándo usarlo frente a alternativas

- `get()` cuando la clave puede faltar y hay un valor razonable por defecto; `dic[clave]` cuando **debe** existir (y si no, el error avisa de un fallo).

## Preguntas de repaso
¿Qué devuelven `d.get("x")` y `d.get("x", 0)` si `"x"` no existe?;;`None` y `0`, sin `KeyError`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|Diccionarios]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Operador-In|Operador in]]
- Fuente: teoría de la UD3, §9; ejemplos guiados, §9
