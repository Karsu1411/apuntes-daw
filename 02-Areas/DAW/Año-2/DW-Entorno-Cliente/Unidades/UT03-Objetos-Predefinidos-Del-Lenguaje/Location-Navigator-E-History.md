---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "location describe la URL actual (href, hostname, pathname, protocol), navigator informa del navegador (language, onLine) y history del historial (length, back()); mejor comprobar características que el nombre del navegador"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 3.3"
aliases: ["location y navigator (JavaScript)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/javascript, flashcards/dwec]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# location, navigator e history

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

**`location`** describe **dónde estamos**: la URL actual (`href`, `hostname`, `pathname`, `protocol`); asignar `location.href` navega a otra página. **`navigator`** expone información y capacidades del navegador (`language`, `onLine`). **`history`** interactúa con el historial (`length`, `back()`, `forward()`). No hay que decidir según el nombre del navegador declarado: mejor comprobar si una característica existe.

## Sintaxis

```js
location.href         // "http://localhost:8000/index.html"
location.hostname     // "localhost"
location.pathname     // "/index.html"
navigator.language    // "es-ES"
navigator.onLine      // true
history.length        // entradas del historial de la pestaña
// history.back();    // volver atrás
```

## Ejemplo mínimo

En la consola, con la página servida en `localhost:8000`:

```js
console.log(location.protocol, location.hostname, location.pathname, navigator.language);
```
Cómo verificarlo: con `file://` el `hostname` sale vacío; con el servidor local, `localhost`.

## Errores encontrados

- `if (navigator.userAgent.includes("Chrome"))` para decidir qué hacer: frágil. Se comprueba la característica (`if ("geolocation" in navigator)`).
- Confundir `location.href` (la URL actual) con un tamaño, o `history.length` con todas las páginas visitadas: son las entradas del historial de esa pestaña. (laboratorio, 7)

## Cuándo usarlo frente a alternativas

- `location` para leer o cambiar la URL; `navigator` para idioma y conexión; `history` para navegación atrás y adelante.

## Preguntas de repaso
¿Qué objeto del navegador da la URL actual y cuál el idioma?;;`location` (por ejemplo `location.href`) y `navigator` (`navigator.language`).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Window|window]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Generar-Contenido|Generar contenido]]
- Fuente: apuntes de la UD3, «3.3 location, navigator e history»
- Ejemplo del aula: Centro de control de una misión web, «Diagnóstico del entorno»
- Laboratorio del aula: experimento 7
