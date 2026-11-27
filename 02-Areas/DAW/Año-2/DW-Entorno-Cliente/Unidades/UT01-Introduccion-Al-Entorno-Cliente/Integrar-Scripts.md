---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Incrustado en <script> o externo con <script src=\"app.js\" defer>; el navegador pide, descarga y ejecuta el archivo; un script solo ve los elementos que ya existen, por eso defer o al final del body"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["script src y defer (JavaScript)"]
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

# Integrar scripts en HTML

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

Un **script** es un conjunto de instrucciones que se ejecuta dentro de un entorno anfitrión (el navegador). Puede ir **incrustado** en `<script>` (ejemplos pequeños) o **externo** con `<script src="app.js">` (lo habitual): el navegador **pide, descarga y ejecuta** ese archivo. **El orden de carga importa:** un script solo puede usar elementos que ya existen cuando se ejecuta; con `defer` (o el `<script>` al final del `<body>`) el HTML ya está analizado.

## Sintaxis

```html
<head>
  <script src="app.js" defer></script>   <!-- src, no href -->
</head>
```

## Ejemplo mínimo

```html
<head><script src="app.js"></script></head>   <!-- SIN defer -->
<body><button id="tema">Cambiar tema</button></body>
```
```js
// app.js
document.querySelector("#tema").addEventListener("click", () => console.log("clic"));
```
Cómo verificarlo: Console muestra `TypeError: Cannot read properties of null (reading 'addEventListener')` (Firefox: `... is null`); con `defer`, funciona.

## Errores encontrados

- **Explicar `<script src>` sin decir que el navegador pide y ejecuta el archivo**, o **confundir `src` con `href`** (examen UD1).
- Ruta de `src` que no coincide con el nombre real del archivo → 404 ([[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Probar-Y-Depurar|probar y depurar]]).

## Cuándo usarlo frente a alternativas

- Externo con `defer` siempre en proyectos; incrustado solo para pruebas.

## Preguntas de repaso
Escribe la etiqueta para cargar un archivo externo `app.js` después de analizar el HTML;;`<script src="app.js" defer></script>`
¿Por qué un script en el `<head>` sin `defer` puede no encontrar un botón?;;Porque se ejecuta antes de que el navegador haya creado el botón: `querySelector` devuelve `null`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/HTML-CSS-Y-JavaScript|HTML, CSS y JavaScript]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Programacion-Dirigida-Por-Eventos|Programación dirigida por eventos]]
