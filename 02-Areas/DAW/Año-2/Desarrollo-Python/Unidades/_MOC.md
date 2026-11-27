---
tipo: moc
ambito: daw/año-2/desarrollo-python/unidades
estado: activo
fecha: 2026-10-27
resumen: "Apuntes de las unidades de Programación en Python: una carpeta por unidad con su índice y una nota por concepto"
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

# Unidades — Programación en Python

**Parte de:** Desarrollo en Python

## Descripción

Cada unidad es una carpeta `UT0X-Titulo/` con su `_MOC` como índice (RA, peso y fechas, conceptos, ejercicios que los mezclan y errores de examen) y una nota `apunte` + `formato/concepto` por concepto: concepto, sintaxis, ejemplo mínimo, errores, cuándo usarlo frente a alternativas y tarjetas `flashcards/python` (Método §6). Los esqueletos UT04–UT06 son todavía notas sueltas: se convierten al retomarlas. El aula y el plan las llaman UD1–UD6; los títulos son los del plan de evaluación.

## Estado actual

UT01 y UT02 procesadas el 2026-10-27 (UT02 por concepto desde el 2026-10-29, UT01 desde el 2026-11-21); UT03 convertida por concepto el 2026-11-21 (14 notas). UT04 a UT06 son esqueletos con las fechas del plan, marcados `flujo/incompleto`.

## Enlaces clave
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]] (RA1, 5 %)
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]] (RA2, 20 %)

**Pendientes de contenido:**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]] (RA4, 15 %; por concepto)
- UT04 — Funciones y programación modular (RA3, 20 %)
- UT05 — Entrada/salida y ficheros (RA5, 15 %)
- UT06 — Programación orientada a objetos (RA6, 25 %)

## Contenido del ámbito
```dataview
TABLE WITHOUT ID choice(file.name = "_MOC", link(file.path, regexreplace(file.folder, ".*/", "")), file.link) AS "Nota", tipo, estado, fecha
WHERE file.path != this.file.path AND (file.folder = this.file.folder OR (file.name = "_MOC" AND regexreplace(file.folder, "/[^/]+$", "") = this.file.folder))
SORT fecha DESC
```

## Tareas abiertas
```dataview
TASK
WHERE startswith(file.folder, this.file.folder) AND !completed
```

## Relacionado
- Desarrollo en Python
