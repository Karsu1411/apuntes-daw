---
tipo: moc
ambito: daw/año-2/dw-entorno-cliente/unidades
estado: activo
fecha: 2026-10-27
resumen: "Apuntes de las unidades de DWEC, una nota por unidad (UT0X-Titulo)"
autoria: ia
revisado_ia: 
tags: []
cssclasses: [karsu, karsu-tipo-moc]
---

> [!info]- Guía: MOC
> Índice de un proyecto, área o subárea. Siempre **_MOC.md** en la raíz de su carpeta.
> Lista a mano los enlaces principales: son los que cuentan para el grafo.
> Las consultas de abajo se rellenan solas.
> **resumen:** qué es este ámbito, en una línea.
> Un MOC principal (raíz de un proyecto o área) sale sin línea Parte de.

# Unidades — DWEC

**Parte de:** Desarrollo Web en Entorno Cliente

## Descripción

Una nota por unidad: `apunte` + `formato/clase`, nombre `UT0X-Titulo` (en el aula se llaman UD1 a UD7). Mazo de tarjetas `flashcards/dwec`.

## Estado actual

El módulo tiene 7 unidades, una por RA. UT01 y UT02 procesadas el 2026-10-27 desde el aula virtual, con tarjetas y ejercicios (UT01 y UT02 por concepto desde el 2026-11-21; UT03, con su material, también; UT04 el 2026-11-27, con los temas 1 y 2, los publicados); UT02 marca lo que entra en el examen UD2-RA2 del 30-10. UT05 a UT07 aún no tienen material: son notas esqueleto con los datos del cronograma, marcadas `flujo/incompleto`.

## Enlaces clave
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]] (RA1; por concepto)
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]] (RA2; por concepto)
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]] (RA3; por concepto)
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]] (RA4; por concepto, temas 1 y 2)

**Pendientes de contenido** (esqueleto con sesiones, pesos y fechas previstas):
- UT05 — Eventos y formularios (RA5)
- UT06 — Modelo de objetos del documento (DOM) (RA6)
- UT07 — Comunicación asíncrona (RA7)

## Contenido del ámbito
```dataview
TABLE WITHOUT ID choice(file.name = "_MOC", link(file.path, regexreplace(file.folder, ".*/", "")), file.link) AS "Nota", tipo, estado, fecha
WHERE startswith(file.folder, this.file.folder) AND file.path != this.file.path AND !contains(file.tags, "#formato/fuente")
SORT fecha DESC
```

## Tareas abiertas
```dataview
TASK
WHERE startswith(file.folder, this.file.folder) AND !completed
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/_MOC|Unidades de DWES]]
