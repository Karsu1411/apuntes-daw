---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "document representa la página cargada: document.title, document.querySelector() para buscar un elemento y textContent para cambiar su texto (el DOM a fondo es de la UD6)"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 3.2"
aliases: ["document (JavaScript)"]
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

# document

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

`document` representa el **documento HTML cargado** (el [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DOM|DOM]]). En la UD3 solo se usa para lo sencillo: leer o cambiar `document.title`, buscar un elemento con `querySelector()` y cambiar su texto con `textContent`. El estudio a fondo del DOM es de la UD6.

## Sintaxis

```js
document.title                         // texto de la pestaña
document.title = "UD3 · Objetos";
const titulo = document.querySelector("h1");   // primer h1 (o null)
titulo.textContent = "Objetos predefinidos en acción";
```

## Ejemplo mínimo

```html
<h1>UD3</h1>
<script>
  document.title = "Cambiado";
  document.querySelector("h1").textContent = "Texto desde JavaScript";
</script>
```
Cómo verificarlo: cambian el título de la pestaña y el `h1`; Ctrl + U sigue mostrando el HTML original.

## Errores encontrados

- `querySelector` que no encuentra nada devuelve `null` → `TypeError` al usar `textContent` (selector mal escrito o script sin `defer`).
- `querySelector(#titulo)` sin comillas (el selector es una cadena: `"#titulo"`) o escribir `text.Content` en lugar de `textContent`. (laboratorio, 4)
- Creer que cambiar `textContent` modifica el archivo HTML: cambia el DOM en memoria, que es lo que muestra Elements en DevTools; al recargar, el cambio desaparece. (laboratorio, 6)

## Cuándo usarlo frente a alternativas

- `document` para leer y cambiar la página; `window` para la ventana.

## Preguntas de repaso
¿Qué devuelve `document.querySelector("#salida")` si no existe ese id y qué error provoca después?;;`null`; al usar `.textContent` sobre él, `TypeError`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Window|window]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Generar-Contenido|Generar contenido]]
- Fuente: apuntes de la UD3, «3.2 document»
- Laboratorio del aula: experimento 4 y experimento 6
