---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "window representa la ventana del navegador y es el contexto global: de él cuelgan document, location, history, navigator, screen y localStorage"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 3.1"
aliases: ["window (JavaScript)"]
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

# window

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

`window` representa la **ventana del navegador** donde se ejecuta la página y es el **contexto global**: de él cuelgan `document`, `location`, `history`, `navigator`, `screen` y `localStorage`, y por eso se pueden escribir sin `window.` delante (`location` es `window.location`). Tiene propiedades como `innerWidth` e `innerHeight` (tamaño interior).

## Sintaxis

```js
window.innerWidth     // ancho interior en píxeles
window.innerHeight
window.location.href  // lo mismo que location.href
```

## Ejemplo mínimo

En la consola del navegador:

```js
console.log(window.innerWidth, window.innerHeight, window.document === document);
```
Cómo verificarlo: cambia el tamaño de la ventana y repite: los valores cambian; la comparación da `true`.

## Errores encontrados

- Usar `window` en Node: no existe (es del navegador).
- Confundir `window` (la ventana) con `document` (la página cargada dentro).
- Tomar `window.innerWidth` por la anchura del documento: es el ancho interior de la ventana gráfica, y cambia al redimensionar. (laboratorio, 7)

## Cuándo usarlo frente a alternativas

- `window` para el tamaño de la ventana, abrir ventanas y lo global; `document` para el contenido.

## Preguntas de repaso
¿Qué es `window` y qué objetos cuelgan de él?;;La ventana del navegador y el contexto global: `document`, `location`, `history`, `navigator`, `screen` y `localStorage`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Document|document]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Location-Navigator-E-History|location, navigator e history]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Ventanas-Secundarias|Ventanas secundarias]]
- Fuente: apuntes de la UD3, «3.1 window»
- Ejemplo del aula: Centro de control de una misión web, «Diagnóstico del entorno»
- Laboratorio del aula: experimento 7
