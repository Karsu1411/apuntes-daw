---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Eligen por la posición en el árbol HTML: descendiente (nav a), hijo directo (nav > ul), hermano adyacente (h2 + p) y por atributo (a[target=\"_blank\"])"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.1"
aliases: ["Combinadores (CSS)"]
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

# Combinadores y selectores de atributo

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

El HTML es un árbol: cada etiqueta está dentro de otra. Los **combinadores** eligen elementos según dónde están respecto a otros, y los **selectores de atributo**, según un atributo y su valor.

## Sintaxis

```css
nav a              { … }  /* descendiente: <a> dentro de nav, a cualquier nivel */
nav > ul           { … }  /* hijo directo: <ul> que cuelga directamente de nav */
h2 + p             { … }  /* hermano adyacente: el <p> justo después de un <h2> */
a[target="_blank"] { … }  /* atributo con ese valor */
```

## Ejemplo mínimo

```html
<h2>Carta</h2>
<p>Primer párrafo tras el título</p>
<p>Segundo párrafo</p>
<a href="https://ejemplo.com" target="_blank">Web externa</a>
```
```css
h2 + p             { font-weight: 700; }
a[target="_blank"]::after { content: " ↗"; }
```
Cómo verificarlo: solo el primer párrafo sale en negrita; el enlace externo lleva la flecha.

## Errores encontrados

- **Selectores larguísimos** (`body div.contenedor ul li a span`): frágiles y muy específicos. Mejor cortos (`.tarjeta p`) o una clase ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Organizacion-Del-CSS|buenas prácticas]]).

## Cuándo usarlo frente a alternativas

- **Descendiente** para lo general (`nav a`); **hijo** cuando un descendiente cogería de más (submenús); **atributo** para marcar enlaces externos o campos por tipo (`input[type="email"]`).

## Preguntas de repaso
Diferencia entre `nav a` y `nav > a`;;`nav a` elige los `<a>` dentro de nav a cualquier nivel; `nav > a`, solo los hijos directos.
¿Qué elige `h2 + p`?;;El `<p>` que va justo después de un `<h2>` (hermano adyacente).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Selectores-Basicos|Selectores básicos]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Pseudoclases-Y-Pseudoelementos|Pseudoclases y pseudoelementos]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 7
