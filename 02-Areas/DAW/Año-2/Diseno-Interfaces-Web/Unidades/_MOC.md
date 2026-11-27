---
tipo: moc
ambito: daw/año-2/diseno-interfaces-web/unidades
estado: activo
fecha: 2026-10-27
resumen: "Apuntes de las unidades de Diseño de Interfaces Web, una nota por unidad (UT0X-Titulo)"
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

# Unidades — Diseño de Interfaces Web

**Parte de:** Diseño de Interfaces Web

## Descripción

Una nota por unidad: `apunte` + `formato/clase` con naturaleza `visual` (principio, ejemplo, decisiones y accesibilidad), más ejercicios de HTML y CSS para hacer en el ordenador. Mazo de tarjetas `flashcards/diw`. La numeración sigue la del aula, que salta del Tema 4 al Tema 6.

## Estado actual

UT00 y UT01 procesadas el 2026-10-27; UT00, UT01 y UT02 por concepto desde el 2026-11-21. Los temas 3, 4 y 6 a 10 son esqueletos sin título ni material, marcados `flujo/incompleto`; se renombran cuando el aula publique su título.

## Enlaces clave
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]] (nivelación, sin RA; por concepto)
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]] (RA1, 15 %; por concepto)

**Pendientes de contenido:**
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]] (por concepto)
- UT03 — Tema 3
- UT04 — Tema 4
- UT06 — Tema 6
- UT07 — Tema 7
- UT08 — Tema 8
- UT09 — Tema 9
- UT10 — Tema 10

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
- Diseño de Interfaces Web
