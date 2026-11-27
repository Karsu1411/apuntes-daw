---
tipo: moc
ambito: daw/año-2/ingles-profesional/gramatica
estado: activo
fecha: 2026-10-28
resumen: "Gramática de Inglés Profesional, una nota por topic del aula (Topic-0X-Titulo) con apunte, adjuntos y ejercicios; tarjetas solo en los topics vistos en clase"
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

# Gramática — Inglés Profesional

**Parte de:** Inglés Profesional

## Descripción

Una nota por topic del aula: `apunte` + `formato/clase` con naturaleza `linguistica` (tema de la sesión, vocabulario, gramática y errores), ejercicios de huecos o transformación y las explicaciones y ejercicios del aula en `Adjuntos/`. Las sesiones `Clase-0X` de la raíz del módulo son el volcado de cada clase y enlazan aquí (Método §6).

**Tarjetas** (`flashcards/ingles`) solo en los topics ya vistos en clase. Los demás llevan el aviso "No visto en clase / por confirmar" y sus tarjetas se crean cuando se den.

## Estado actual

Al 2026-10-28: los 12 topics procesados. Vistos en clase y con tarjetas: 2, 3, 4 y 5 (el 5, solo en parte). Sin ver: 1 y 6 a 12.

## Enlaces clave

**Vistos en clase**
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-02-Present-Continuous|Topic 2 — Present Continuous]] (Clase 1)
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-03-Past-Continuous|Topic 3 — Past Continuous]] (Clase 1)
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-04-Past-Simple|Topic 4 — Past Simple]] (Clase 2)
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-05-Future-Simple|Topic 5 — Future Simple]] (Clase 1, en parte)

**No vistos en clase / por confirmar**
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-01-Present-Simple|Topic 1 — Present Simple]]
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-06-Perfect-Tenses|Topic 6 — Perfect Tenses]]
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-07-Comparatives-And-Superlatives|Topic 7 — Comparatives and Superlatives]]
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-08-Conditionals|Topic 8 — Conditionals]] (2.º trimestre)
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-09-Passive-Voice|Topic 9 — Passive Voice]] (2.º trimestre)
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-10-Reported-Speech|Topic 10 — Reported Speech]] (2.º trimestre)
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-11-Modals|Topic 11 — Modals]] (parte en cada trimestre)
- [[02-Areas/DAW/Año-2/Ingles-Profesional/Gramatica/Topic-12-Relative-Clauses|Topic 12 — Relative Clauses]] (2.º trimestre)

## Contenido del ámbito
```dataview
TABLE WITHOUT ID file.link AS "Nota", estado, fecha
WHERE startswith(file.folder, this.file.folder) AND file.path != this.file.path AND !contains(file.tags, "#formato/fuente")
SORT file.name ASC
```

## Tareas abiertas
```dataview
TASK
WHERE startswith(file.folder, this.file.folder) AND !completed
```

## Relacionado
- Clase 1 y Clase 2: los volcados de clase
