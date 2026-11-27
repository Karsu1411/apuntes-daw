---
tipo: moc
ambito: daw/año-2/despliegue-aplicaciones-web/unidades
estado: activo
fecha: 2026-10-06
resumen: "Apuntes de las unidades de Despliegue de Aplicaciones Web, una nota por unidad (UT0X-Titulo)"
tags: []
---

> [!info]- Guía: MOC
> Índice de un proyecto, área o subárea. Siempre **_MOC.md** en la raíz de su carpeta.
> Lista a mano los enlaces principales: son los que cuentan para el grafo.
> Las consultas de abajo se rellenan solas.
> **resumen:** qué es este ámbito, en una línea.
> Si es un MOC principal (raíz de un proyecto o área), borra la línea Parte de.

# Unidades — Despliegue de Aplicaciones Web

**Parte de:** Despliegue de Aplicaciones Web

## Descripción

Una entrada por unidad del aula virtual. Formato por concepto (Método §6): carpeta `UT0X-Titulo/` con su `_MOC.md` y una nota por concepto (UT02 desde el 2026-11-20). Las unidades antiguas de una sola nota (`apunte` + `formato/clase`) se convierten al retomarlas.

## Estado actual

El aula tiene 9 unidades. UT01 y UT02 procesadas el 2026-10-27 desde el aula, con tarjetas (`flashcards/despliegue`) y ejercicios de Docker y Git. UT02 convertida a carpeta con 23 notas de concepto el 2026-11-20. UT03 a UT09 aún no tienen material: son notas esqueleto con sus pesos de evaluación, marcadas `flujo/incompleto`.

## Enlaces clave
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]] (RA1, RA6)
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]] (RA1, RA2; por concepto)
- Apuntes UT01: Arquitecturas web, Contenedores, Control de versiones

**Pendientes de contenido** (esqueleto con instrumentos y pesos):
- UT03 — Servidores de aplicaciones (RA1, RA3)
- UT04 — Transferencia de archivos (RA4)
- UT05 — Resolución de nombres y autenticación centralizada (RA5)
- UT06 — Administración de un sistema de control de versiones (RA6)
- UT07 — Fundamentos de computación en la nube (RA1 a RA5)
- UT08 — Integración continua (RA6)
- UT09 — Documentación técnica (RA6)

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
