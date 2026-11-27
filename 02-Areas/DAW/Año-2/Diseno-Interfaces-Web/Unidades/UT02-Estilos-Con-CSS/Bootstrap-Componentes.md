---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Clases de utilidad (m-3, p-3, d-flex, d-none d-md-block, text-center, img-fluid), componentes (navbar, card, btn, alert, table, form-control) y personalización con tu CSS después, variables --bs- o Sass"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.10"
aliases: ["Componentes de Bootstrap"]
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

# Bootstrap: utilidades, componentes y personalización

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Bootstrap trae **clases de utilidad** para ajustar casi todo desde el HTML sin escribir CSS (márgenes, rellenos, Flexbox, mostrar u ocultar por breakpoint, texto, colores) y **componentes** listos: menú `navbar` (con botón de hamburguesa en móvil, que necesita el JavaScript de Bootstrap), tarjetas `card`, botones `btn`, alertas, tablas y formularios. Para que no parezca Bootstrap se **personaliza**: con tu CSS cargado después, con sus variables CSS (`--bs-…`) o compilándolo con Sass (la más potente).

*[imagen no publicada]*

## Sintaxis

```html
<!-- utilidades -->
<div class="d-flex justify-content-between gap-3 p-3 mb-2 bg-dark text-white rounded shadow">…</div>
<p class="d-none d-md-block">Solo desde md</p>
<img class="img-fluid" src="cafe.jpg" alt="Café">

<!-- tarjetas en rejilla: 1 columna en móvil, 3 desde md -->
<div class="row row-cols-1 row-cols-md-3 g-4">
  <div class="col">
    <div class="card h-100">
      <img src="img/espresso.jpg" class="card-img-top" alt="Espresso">
      <div class="card-body">
        <h3 class="card-title h5">Espresso</h3>
        <a href="carta.html" class="btn btn-warning">Ver en la carta</a>
      </div>
    </div>
  </div>
</div>
```
```css
:root { --bs-primary: #6F4E37; }          /* variables de Bootstrap */
.btn-warning { background: #F28C28; }    /* tu CSS, después */
```
```scss
$primary: #6F4E37;                        // compilando Bootstrap con Sass
```

## Ejemplo mínimo

```html
<nav class="navbar navbar-expand-md bg-dark" data-bs-theme="dark">
  <div class="container">
    <a class="navbar-brand" href="index.html">Café Malasaña</a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#menu"
            aria-controls="menu" aria-expanded="false" aria-label="Mostrar u ocultar el menú">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="menu">
      <ul class="navbar-nav ms-auto">
        <li class="nav-item"><a class="nav-link active" href="#">Inicio</a></li>
        <li class="nav-item"><a class="nav-link" href="#">Carta</a></li>
      </ul>
    </div>
  </div>
</nav>
```
Cómo verificarlo: por debajo de 768 px sale el botón ☰ y el menú se despliega al pulsarlo (con el `<script>` de Bootstrap); por encima, menú horizontal. En F12 → Estilos se ve qué reglas de Bootstrap vence tu `estilos.css`.

## Errores encontrados

- **Navbar sin el `<script>` de Bootstrap:** el botón de hamburguesa no abre nada.
- **Quitar los atributos `aria-*` del botón:** el lector de pantalla no sabe qué hace (accesibilidad).
- Usar Bootstrap sin personalizar: todas las webs se parecen.
- `row-cols-md-3` sin `g-…`: tarjetas pegadas; `h-100` para que todas midan igual.

## Cuándo usarlo frente a alternativas

- Utilidades para ajustes puntuales; componentes copiados de la documentación (getbootstrap.com) y adaptados; Sass cuando hay que cambiar la paleta o la rejilla a fondo.

## Preguntas de repaso
Clases de Bootstrap para ocultar algo en móvil y mostrarlo desde md;;`d-none d-md-block`.
Tres formas de personalizar Bootstrap;;Tu CSS cargado después, sus variables CSS `--bs-…` en `:root`, o compilarlo con Sass cambiando sus variables (`$primary`).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Bootstrap-Rejilla|Bootstrap: rejilla]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Reset-Y-Redefinir-Estilos|Reset y redefinir estilos]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Sass-Variables-Y-Anidamiento|Sass]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 37, 38, 39, 40, 41
