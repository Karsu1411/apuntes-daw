---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Las propiedades de texto (color, font-family, font-size, line-height, text-align) se heredan; las de caja (margin, padding, border, background) no; inherit fuerza a heredar"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.1"
aliases: ["Herencia (CSS)"]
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

# Herencia

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Algunas propiedades pasan de un elemento a sus descendientes: las **de texto** se heredan y basta con ponerlas una vez en `body`. Las **de caja** (márgenes, rellenos, bordes, fondos) no se heredan. El valor `inherit` obliga a un elemento a tomar el valor de su padre.

*[imagen no publicada]*

## Sintaxis

```css
body { font-family: "Open Sans", sans-serif; color: #16213E; }  /* lo heredan h1, p, li... */
a    { color: inherit; }   /* los enlaces no heredan el color: así sí */
```

## Ejemplo mínimo

```html
<body>
  <h1>Café Malasaña</h1>
  <p>Texto con un <a href="#">enlace</a>.</p>
</body>
```
```css
body { font-family: Georgia, serif; color: #6F4E37; border: 2px solid; }
a    { color: inherit; }
```
Cómo verificarlo: título, párrafo y enlace salen en Georgia y marrón; el borde solo lo tiene `body`. En F12 → Estilos aparece "Heredado de body".

## Errores encontrados

- Poner `font-family` en cada elemento: sobra; va una vez en `body`.
- Esperar que un enlace herede el color: el navegador le da el suyo (azul); hace falta `color: inherit`.

## Cuándo usarlo frente a alternativas

- Herencia para la tipografía y el color base; reglas propias para todo lo de caja.

## Preguntas de repaso
¿Qué propiedades se heredan y cuáles no?;;Se heredan las de texto (`color`, `font-*`, `line-height`, `text-align`); no las de caja (`margin`, `padding`, `border`, `background`).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Cascada-Y-Especificidad|Cascada y especificidad]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Propiedades-De-Texto|Propiedades de texto]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 14
