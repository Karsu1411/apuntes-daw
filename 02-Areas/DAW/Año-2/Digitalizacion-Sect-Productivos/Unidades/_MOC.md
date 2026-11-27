---
tipo: moc
ambito: daw/año-2/digitalizacion-sect-productivos/unidades
estado: activo
fecha: 2026-10-27
resumen: "Apuntes de las unidades de Digitalización, una nota por unidad (UT0X-Titulo)"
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

# Unidades — Digitalización

**Parte de:** Digitalización Aplicada a los Sectores Productivos

## Descripción

Una nota por unidad: `apunte` + `formato/clase` con naturaleza `conceptual` (la explicación con palabras propias va en "Aplicación a un caso"). Mazo de tarjetas `flashcards/digitalizacion`.

## Estado actual

El aula tiene 6 unidades. UT01 y UT06 procesadas el 2026-10-27; de la UT06 solo el contenido, no el proyecto. UT02 a UT05 son esqueletos sin material, marcados `flujo/incompleto`.

## Enlaces clave
- [[02-Areas/DAW/Año-2/Digitalizacion-Sect-Productivos/Unidades/UT01-Fundamentos-IT-OT|UT01 — Fundamentos IT/OT]] (RA1, 15 %)
- [[02-Areas/DAW/Año-2/Digitalizacion-Sect-Productivos/Unidades/UT06-Proyecto-De-Transformacion|UT06 — Proyecto de transformación]] (RA6, 25 %)

**Pendientes de contenido:**
- UT02 — Tecnología habilitadora digital (THD)
- UT03 — Infraestructura cloud y conectividad
- UT04 — Inteligencia artificial
- UT05 — Importancia de los datos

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
- Digitalización
