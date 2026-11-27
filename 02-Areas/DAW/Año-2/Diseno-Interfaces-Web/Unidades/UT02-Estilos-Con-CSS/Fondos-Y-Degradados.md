---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "background-color, background-image (imagen o degradado), background-size (cover rellena y recorta, contain se ve entera), background-position y background-repeat; los degradados no pesan"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.5"
aliases: ["Fondos (CSS)"]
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

# Fondos y degradados

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

El fondo de una caja puede ser un **color**, una **imagen** o un **degradado** (`linear-gradient`, `radial-gradient`). `background-size` decide cómo se ajusta: **`cover`** rellena todo el hueco (puede recortar) y **`contain`** se ve entera (puede dejar huecos). `background-position` la coloca y `background-repeat` decide si se repite en mosaico. Los degradados no hay que descargarlos y se adaptan a cualquier tamaño.

*[imagen no publicada]*

## Sintaxis

```css
.hero {
  background-image: url("../img/cafeteria.jpg");   /* ruta relativa al .css */
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}
.banner { background: linear-gradient(135deg, #6F4E37, #F28C28); }
.sol    { background: radial-gradient(circle, #FDE68A, #F59E0B); }
```

## Ejemplo mínimo

```html
<header class="banner">Café Malasaña</header>
```
```css
.banner { background: linear-gradient(to right, #6F4E37, #F28C28); color: white; padding: 48px 24px; }
```
Cómo verificarlo: estrecha la ventana; el degradado se adapta sin pixelarse. En F12, el editor de color permite cambiar los puntos del degradado.

## Errores encontrados

- **Ruta de la imagen relativa al HTML** cuando el CSS está en `css/`: la ruta de `url()` es relativa al archivo `.css` (`../img/...`).
- **Texto sobre imagen sin comprobar el contraste** (UT1): si no se lee, una capa oscura semitransparente o un degradado encima.
- Una imagen que da información como fondo: no tiene `alt`; si importa, va como `<img>`.

## Cuándo usarlo frente a alternativas

- Fondo para lo decorativo; `<img>` con `alt` para lo que es contenido. Degradado antes que una imagen si basta.

## Preguntas de repaso
Diferencia entre `background-size: cover` y `contain`;;`cover` rellena todo el hueco y puede recortar; `contain` muestra la imagen entera y puede dejar huecos.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Imagenes-Adaptables|Imágenes adaptables]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Bordes-Y-Sombras|Bordes y sombras]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 45, 46
