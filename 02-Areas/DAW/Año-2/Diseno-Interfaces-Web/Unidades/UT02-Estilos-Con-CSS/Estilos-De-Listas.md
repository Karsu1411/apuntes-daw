---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "list-style cambia viñetas y números (disc, square, decimal, upper-roman, none); un menú es una <ul> sin viñetas, márgenes ni relleno y con display: flex"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.4"
aliases: ["Listas (CSS)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/html-css, flashcards/diw]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-visual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Estilos de listas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

`list-style` (o `list-style-type`) cambia la viñeta o la numeración: `disc` (por defecto), `square`, `decimal`, `upper-roman` o `none`. Los **menús de navegación** son listas `<ul>` a las que se quitan viñetas, margen y relleno, y se ponen en fila con `display: flex` (UT1).

## Sintaxis

```css
ul.carta { list-style: square; }
ol       { list-style-type: upper-roman; }
.sin-estilo { list-style: none; margin: 0; padding: 0; }
nav ul      { display: flex; gap: 24px; }
```

## Ejemplo mínimo

```html
<nav>
  <ul class="sin-estilo">
    <li><a href="#">Inicio</a></li>
    <li><a href="#">Carta</a></li>
    <li><a href="#">Contacto</a></li>
  </ul>
</nav>
```
```css
.sin-estilo { list-style: none; margin: 0; padding: 0; display: flex; gap: 24px; }
```
Cómo verificarlo: sale un menú horizontal sin viñetas ni sangría.

## Errores encontrados

- Quitar solo `list-style`: queda la sangría del `padding` del navegador. Hay que poner `margin: 0; padding: 0`.
- Hacer un menú con `<div>` sueltos: se pierde la semántica de lista dentro de `<nav>` (accesibilidad).

## Cuándo usarlo frente a alternativas

- `<ul>` + `.sin-estilo` + `flex` para menús; `<ol>` cuando el orden importa (pasos).

## Preguntas de repaso
Tres declaraciones para quitar el aspecto de lista a un `<ul>` de menú;;`list-style: none; margin: 0; padding: 0;` (y `display: flex` para ponerlo en fila).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estilos-De-Tablas|Estilos de tablas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estados-De-Enlace|Estados de enlace]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 41
