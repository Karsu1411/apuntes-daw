---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "in comprueba si un elemento está en una colección y da True o False: un trozo en una cadena, un valor en una lista o tupla, una clave en un diccionario"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§2 y 9) y «Ejemplos guiados · UD3 · RA4» (§2 y 9)"
aliases: ["Operador in (Python)"]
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

# Operador in

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

`in` es el operador de **pertenencia**: devuelve `True` si un elemento está en una colección. En una cadena busca un fragmento; en una lista o tupla, un valor; en un diccionario, una **clave** (no un valor). `not in` es lo contrario.

## Sintaxis

```python
"Python" in "Estoy aprendiendo Python"   # True
22 in [22, 80, 443]                      # True
"ram" in {"ram": 16}                     # True: busca en las claves
16 in {"ram": 16}                        # False
"x" not in "hola"                        # True
```

## Ejemplo mínimo

```python
puertos = [22, 80, 443]
puerto = 8080
if puerto not in puertos:
    puertos.append(puerto)
print(puertos)    # [22, 80, 443, 8080]
```

## Errores encontrados

- Esperar que `"python" in "Python"` sea `True`: distingue mayúsculas. Se normaliza antes con `lower()`.
- Buscar un **valor** en un diccionario con `in`: busca en las claves; para los valores, `in dic.values()`.

## Cuándo usarlo frente a alternativas

- `in` antes de acceder a una clave o de añadir sin repetir; para acceder sin comprobar, [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodo-Get|get()]].

## Preguntas de repaso
¿Qué busca `in` en un diccionario?;;Las claves, no los valores (`"ram" in {"ram": 16}` es `True`; `16 in {...}` es `False`).

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Cadenas|Cadenas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|Diccionarios]]
- Fuente: teoría de la UD3, §2 y §9; ejemplos guiados, §2 y §9
