---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "En línea (style, solo ese elemento y casi nunca), interna (<style>, esa página) y externa (<link>, toda la web, la recomendada); varios <link> mejor que @import y el CSS propio después del de un framework"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.2"
aliases: ["Aplicar CSS (DIW)"]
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

# Formas de aplicar CSS

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

El CSS se une al HTML de tres formas: **en línea** (atributo `style`, afecta a un elemento y tiene máxima prioridad), **interna** (`<style>` en el `<head>`, afecta a esa página) y **externa** (`<link>` a un `.css`, afecta a todas las páginas que lo enlacen). La externa es la recomendada: homogénea, un cambio vale para toda la web, el navegador la guarda en caché y separa contenido de aspecto.

*[imagen no publicada]*
*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

```html
<p style="color: red;">Aviso</p>                       <!-- en línea -->

<head>
  <style> p { color: #16213E; } </style>                <!-- interna -->
  <link rel="stylesheet" href="css/estilos.css">        <!-- externa -->
</head>
```

## Ejemplo mínimo

```html
<head>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
  <link rel="stylesheet" href="css/estilos.css">   <!-- el tuyo, DESPUÉS -->
</head>
```
Cómo verificarlo: en F12 → Red (Network), `estilos.css` se descarga una vez y en la segunda página sale de la caché.

## Errores encontrados

- **Estilo en línea para dar aspecto:** mezcla contenido y diseño y gana a casi todo; cambiar un color obliga a buscarlo en todas las páginas. Solo si el valor lo calcula un programa (el ancho de una barra de progreso) o para una prueba.
- **`@import url("otra.css")`:** los archivos se descargan uno detrás de otro; mejor varios `<link>`.
- **HTML de aspecto obsoleto:** `<font>`, `<center>`, `align`, `bgcolor`, `<table border>`. Se sustituyen por CSS. `<strong>` y `<em>` sí siguen: indican significado.

## Cuándo usarlo frente a alternativas

- **Externa** siempre para la web. **Interna** para una página suelta de prueba. **En línea**, solo valores calculados por un programa.

## Preguntas de repaso
Tres formas de aplicar CSS y cuál se recomienda;;En línea (`style`), interna (`<style>`) y externa (`<link rel="stylesheet">`); la externa: un archivo para toda la web, en caché y separada del contenido.
¿Por qué tu `estilos.css` va después del CSS de un framework?;;Porque a igualdad de especificidad gana el último: así puedes redefinir el framework.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Cascada-Y-Especificidad|Cascada y especificidad]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Bootstrap-Rejilla|Bootstrap: rejilla]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 19, 20, 21, 22
