---
tipo: moc
ambito: daw/año-2/dw-entorno-servidor/unidades
estado: activo
fecha: 2026-10-06
resumen: "Apuntes de las unidades de DWES, una nota por unidad (UT0X-Titulo)"
tags: []
---

> [!info]- Guía: MOC
> Índice de un proyecto, área o subárea. Siempre **_MOC.md** en la raíz de su carpeta.
> Lista a mano los enlaces principales: son los que cuentan para el grafo.
> Las consultas de abajo se rellenan solas.
> **resumen:** qué es este ámbito, en una línea.
> Si es un MOC principal (raíz de un proyecto o área), borra la línea Parte de.

# Unidades — DWES

**Parte de:** Desarrollo Web en Entorno Servidor

## Descripción

Una entrada por unidad del aula virtual. Formato por concepto (Método §6): carpeta `UT0X-Titulo/` con su `_MOC.md` y una nota por concepto (UT04 desde el 2026-11-20). Las unidades antiguas de una sola nota (`apunte` + `formato/clase`) se convierten al retomarlas.

## Estado actual

UT01 a UT05 procesadas el 2026-10-27 desde el aula virtual, con tarjetas (`flashcards/dwes`) y ejercicios para el entorno Docker. UT04 convertida a carpeta con 16 notas de concepto el 2026-11-20; UT05 (7 notas), UT01 (8), UT02 (7) y UT03 (11), el 2026-11-21. El aula tiene 9 unidades; UT06 a UT09 aún no tienen material: son notas esqueleto con sus tareas y fechas, marcadas `flujo/incompleto`.

## Enlaces clave
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]] (RA1; por concepto)
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]] (RA2; por concepto)
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]] (RA3; por concepto)
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]] (RA6; por concepto)
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]] (RA4; por concepto)

**Pendientes de contenido** (sin material en el aula a 2026-10-27; esqueleto con tareas y fechas):
- UT06 — Arquitectura MVC (RA5)
- UT07 — Servicios web (RA7)
- UT08 — Aplicaciones de una sola página (RA8)
- UT09 — Web híbrida (RA9)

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
- 
