---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "HTML dice qué hay (estructura y significado), CSS cómo se ve y JavaScript qué hace; cada cambio debería tocar sobre todo una de las tres"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["Papel de HTML, CSS y JS"]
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

# HTML, CSS y JavaScript

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

Cada tecnología cumple un papel: **HTML** dice **qué hay** (estructura, significado e identificadores), **CSS** **cómo se ve** y **JavaScript** **qué hace** (comportamiento). Separarlas hace que cada cambio toque sobre todo una de las tres: cambiar un color no debería obligar a tocar el JavaScript.

## Sintaxis

```html
<button id="tema">Cambiar tema</button>   <!-- HTML: qué hay -->
```
```css
.oscuro { background: #222; color: #eee; }   /* CSS: cómo se ve */
```
```js
document.querySelector("#tema")          // JS: qué hace
  .addEventListener("click", () => document.body.classList.toggle("oscuro"));
```

## Ejemplo mínimo

El tema oscuro con las tres piezas de arriba: JavaScript solo **añade o quita una clase**; los colores están en CSS.

Cómo verificarlo: cambiar los colores del tema oscuro no obliga a tocar `app.js`.

## Errores encontrados

- **No separar lo que hace HTML (estructura e identificadores) de lo que hace JavaScript** (detectar el clic, cambiar el texto) al explicarlo (examen UD1).
- Cambiar estilos desde JavaScript (`elemento.style.color = ...`) en lugar de una clase.

## Cuándo usarlo frente a alternativas

- JavaScript cambia clases; los estilos de cada estado van en CSS.

## Preguntas de repaso
¿Qué responde cada tecnología: HTML, CSS y JavaScript?;;HTML: qué hay (estructura y significado). CSS: cómo se ve. JavaScript: qué hace (comportamiento).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Integrar-Scripts|Integrar scripts]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Que-Es-HTML|Qué es HTML (DIW)]]
