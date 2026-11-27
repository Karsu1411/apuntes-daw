---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "upper() y lower() cambian mayúsculas, strip() quita espacios exteriores, replace() sustituye y split() divide en una lista; todos devuelven un valor nuevo y hay que guardarlo"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§4) y «Ejemplos guiados · UD3 · RA4» (§4)"
aliases: ["Métodos de str (Python)"]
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

# Métodos de cadenas

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Las cadenas traen **métodos** (funciones que se llaman con un punto): `upper()` y `lower()` pasan a mayúsculas o minúsculas, `strip()` quita los espacios del principio y del final, `replace(viejo, nuevo)` sustituye un fragmento y `split(separador)` divide la cadena y **devuelve una lista**. Como la cadena es inmutable, **devuelven una cadena nueva**: hay que guardar el resultado.

## Sintaxis

```python
texto = "  Hola Mundo  "
texto.strip()                 # 'Hola Mundo'
texto.upper()                 # '  HOLA MUNDO  '
"a-b-c".replace("-", "/")     # 'a/b/c'
"Ana,Luis,Marta".split(",")   # ['Ana', 'Luis', 'Marta']
```

## Ejemplo mínimo

```python
comando = "  REINICIAR Servidor  "
comando = comando.strip().lower()     # se encadenan y se guarda
print(comando)                        # reiniciar servidor
partes = "23.5;61;1013".split(";")
print(partes, float(partes[0]))       # ['23.5', '61', '1013'] 23.5
```

## Errores encontrados

- `nombre.upper()` sin guardarlo: `nombre` sigue igual (la cadena es inmutable). Va `nombre = nombre.upper()`.
- Los trozos de `split()` son cadenas: para operar hay que convertirlos (`float(partes[0])`).

## Cuándo usarlo frente a alternativas

- `strip()` y `lower()` para **normalizar** lo que escribe el usuario antes de compararlo; `split()` para convertir una línea de datos en lista.

## Preguntas de repaso
¿Por qué `nombre.upper()` solo no cambia `nombre`?;;Porque las cadenas son inmutables: el método devuelve una nueva y hay que guardarla (`nombre = nombre.upper()`).
¿Qué devuelve `"Ana,Luis".split(",")`?;;Una lista: `['Ana', 'Luis']`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Cadenas|Cadenas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Listas|Listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|Validar entrada]]
- Fuente: teoría de la UD3, §4; ejemplos guiados, §4
