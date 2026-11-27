---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "El DOM es el árbol de objetos que el navegador construye a partir del HTML; JavaScript lo consulta y lo modifica, y Elements muestra el DOM actual, que puede no coincidir con el HTML original"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["DOM (JavaScript)"]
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

# DOM

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

El **DOM** (*Document Object Model*) es la estructura de **objetos en forma de árbol** que el navegador construye al analizar el HTML. JavaScript no toca el archivo HTML: consulta y **modifica el DOM**, y el navegador repinta. Por eso el panel **Elements** muestra el DOM **actual**, que puede haber cambiado respecto al HTML descargado (se estudia a fondo en la UD6).

## Sintaxis

```js
const titulo = document.querySelector("h1");   // buscar un nodo
titulo.textContent = "Nuevo título";           // cambiar su texto
document.body.classList.add("oscuro");         // cambiar sus clases
```

## Ejemplo mínimo

```html
<h1>Café Malasaña</h1>
<script>
  document.querySelector("h1").textContent = "Cambiado por JavaScript";
</script>
```
Cómo verificarlo: Ctrl + U (ver código fuente) muestra el texto original; F12 → Elements, el cambiado.

## Errores encontrados

- Pensar que JavaScript modifica el archivo `.html`: solo cambia el DOM en memoria; al recargar, vuelve el original.

## Cuándo usarlo frente a alternativas

- Elements para ver qué hay **ahora** en la página; el código fuente para ver qué mandó el servidor.

## Preguntas de repaso
DOM;;;Estructura de objetos en forma de árbol que el navegador construye al analizar el HTML; JavaScript la consulta y la modifica.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Navegador-Como-Plataforma|El navegador como plataforma]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DevTools|DevTools]]
