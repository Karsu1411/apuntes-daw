---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "Una estructura de datos guarda varios valores relacionados: texto en una cadena, valores ordenados que cambian en una lista, fijos en una tupla y campos con nombre en un diccionario"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§1 y 11) y «Ejemplos guiados · UD3 · RA4» (§1 y 11)"
aliases: ["Elegir estructura de datos (Python)"]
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

# Elegir la estructura de datos

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Hasta la UT02 una variable guardaba un valor. Una **estructura de datos** (colección) organiza **varios valores relacionados** para consultarlos, modificarlos o recorrerlos. Antes de programar se elige cuál según lo que hay que guardar.

## Sintaxis

| Necesidad | Estructura | Ejemplo |
|---|---|---|
| Trabajar con texto | Cadena (`str`) | `"Python"` |
| Valores ordenados y modificables | Lista (`list`) | `[7, 8, 6]` |
| Valores ordenados que no deben cambiar | Tupla (`tuple`) | `(40.4, -3.7)` |
| Campos relacionados con nombre | Diccionario (`dict`) | `{"ram": 16}` |

## Ejemplo mínimo

```python
nombre = "PC-01"                                # cadena: un texto
temperaturas = [18.5, 19.0, 21.2]               # lista: crece y cambia
resolucion = (1920, 1080)                       # tupla: fija
equipo = {"nombre": "PC-01", "ram": 16}         # diccionario: campos
print(type(nombre), type(temperaturas), type(resolucion), type(equipo))
```
Salida: `<class 'str'> <class 'list'> <class 'tuple'> <class 'dict'>`.

## Errores encontrados

- Usar una lista para los datos de **un** registro (`["PC-01", 16, "Linux"]`): hay que recordar qué significa cada posición. Con un diccionario, cada dato tiene nombre.
- Una variable por valor (`nota1`, `nota2`, `nota3`...): no se puede recorrer con `for`.

## Cuándo usarlo frente a alternativas

- Varios registros con los mismos campos: una [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Lista-De-Diccionarios|lista de diccionarios]].

## Preguntas de repaso
¿Qué estructura para: nombres de alumnos, coordenadas fijas, datos de un ordenador y una frase?;;Lista, tupla, diccionario y cadena.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Cadenas|Cadenas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Listas|Listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Tuplas|Tuplas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|Diccionarios]]
- Fuente: teoría de la UD3, §1 y §11; ejemplos guiados, §1 y §11
