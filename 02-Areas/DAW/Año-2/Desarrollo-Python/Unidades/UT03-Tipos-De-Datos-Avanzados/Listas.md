---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "Una lista ([ ]) guarda varios elementos ordenados y modificables; se consulta por índice, len() da cuántos hay y sum() suma los numéricos"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§5) y «Ejemplos guiados · UD3 · RA4» (§5)"
aliases: ["Listas (Python)"]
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

# Listas

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Una **lista** (`list`) almacena varios elementos **ordenados** y **modificables** (es mutable). Se escribe entre corchetes, separando con comas; se consulta por [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Indices-Y-Slicing|índice]], `len()` dice cuántos hay y, si son números, `sum()`, `max()` y `min()` operan con todos.

## Sintaxis

```python
modulos = ["Python", "DWEC", "DIW"]
modulos[0]       # 'Python'
modulos[-1]      # 'DIW'
len(modulos)     # 3
notas = [7.5, 8.0, 6.5, 9.0]
sum(notas)       # 31.0
vacia = []
```

## Ejemplo mínimo

```python
consumo = [512, 768, 1024, 640]   # MB de memoria
print("Mediciones:", len(consumo))
print("Media:", sum(consumo) / len(consumo), "MB")
print("Pico:", max(consumo), "MB")
```
Salida: `Mediciones: 4`, `Media: 736.0 MB`, `Pico: 1024 MB`.

## Errores encontrados

- Dividir entre `len(lista)` con la lista vacía → `ZeroDivisionError`. Se comprueba antes (`if notas:`).
- `sum()` con cadenas dentro → `TypeError`; los datos leídos con `input()` o `split()` hay que convertirlos.

## Cuándo usarlo frente a alternativas

- Lista para una colección que crece o cambia; si no debe cambiar, [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Tuplas|tupla]]; si cada dato tiene nombre, [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|diccionario]].

## Preguntas de repaso
Media de una lista `notas` en una línea, y qué pasa si está vacía;;`sum(notas) / len(notas)`; con la lista vacía da `ZeroDivisionError`, hay que comprobarlo antes.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Modificar-Listas|Modificar listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Colecciones|Recorrer colecciones]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Indices-Y-Slicing|Índices y slicing]]
- Fuente: teoría de la UD3, §5; ejemplos guiados, §5
