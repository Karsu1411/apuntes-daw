---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "append() añade al final, insert() en una posición, remove() quita la primera aparición de un valor, pop() quita y devuelve, sort() ordena la propia lista y lista[i] = x cambia un elemento"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§6) y «Ejemplos guiados · UD3 · RA4» (§6)"
aliases: ["append, remove, pop (Python)"]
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

# Modificar listas

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Las listas son **mutables**: se cambian en el sitio. `append(valor)` añade al final; `insert(pos, valor)`, en una posición; `remove(valor)` quita la **primera** aparición de ese valor; `pop()` quita y **devuelve** el último (o el de la posición indicada); `sort()` ordena la propia lista; y `lista[i] = valor` cambia un elemento.

## Sintaxis

```python
alumnos = ["Ana", "Luis"]
alumnos.append("Marta")     # ['Ana', 'Luis', 'Marta']
alumnos.insert(0, "Eva")    # ['Eva', 'Ana', 'Luis', 'Marta']
alumnos.remove("Luis")      # ['Eva', 'Ana', 'Marta']
ultimo = alumnos.pop()      # 'Marta' y ['Eva', 'Ana']
alumnos.sort()              # ['Ana', 'Eva']
alumnos[0] = "Ana María"    # ['Ana María', 'Eva']
```

## Ejemplo mínimo

```python
cola = ["informe.pdf", "foto.png"]
cola.append("factura.pdf")          # llega un trabajo
siguiente = cola.pop(0)             # se imprime el primero
print("Imprimiendo", siguiente, "· pendientes:", cola)
```
Salida: `Imprimiendo informe.pdf · pendientes: ['foto.png', 'factura.pdf']`.

## Errores encontrados

- `remove()` de un valor que no está → `ValueError: list.remove(x): x not in list`. Se comprueba antes con `in`.
- `lista = lista.sort()` deja `None`: `sort()` ordena en el sitio y no devuelve nada. Si se quiere una copia ordenada, `sorted(lista)`.
- `pop()` en una lista vacía → `IndexError`.

## Cuándo usarlo frente a alternativas

- `append` para ir acumulando; `pop(0)` para una cola (primero en llegar, primero en salir); `sorted()` cuando no se quiere tocar la original.

## Preguntas de repaso
Diferencia entre `remove(x)` y `pop()`;;`remove(x)` quita la primera aparición del valor `x`; `pop()` quita por posición (el último si no se indica) y devuelve el elemento.
¿Qué hay en `lista` tras `lista = lista.sort()`?;;`None`: `sort()` ordena en el sitio y no devuelve nada. Se escribe `lista.sort()` solo, o `sorted(lista)` para una copia.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Listas|Listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Mutable-E-Inmutable|Mutable e inmutable]]
- Fuente: teoría de la UD3, §6; ejemplos guiados, §6
