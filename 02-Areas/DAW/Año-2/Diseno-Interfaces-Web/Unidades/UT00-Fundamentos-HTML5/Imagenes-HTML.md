---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "img con src y alt siempre (alt=\"\" si es decorativa), width y height para que no salte al cargar, loading=\"lazy\" para las de abajo y figure con figcaption para una imagen con pie"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.5"
aliases: ["Imágenes (HTML)"]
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

# Imágenes

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

`img` es una etiqueta vacía que necesita **`src`** (la ruta) y **`alt`** (texto alternativo, lo que lee un lector de pantalla y lo que sale si no carga). Una imagen **decorativa** lleva `alt=""`: vacío, pero presente. `width` y `height` reservan el hueco y evitan que la página salte al cargar; `loading="lazy"` retrasa las que están más abajo. `figure` + `figcaption` es una imagen con pie. Una imagen como enlace va dentro del `a`.

## Sintaxis

```html
<img src="img/cafe.jpg" alt="Taza de capuchino con arte latte" width="400" height="300" loading="lazy">
<img src="img/adorno.svg" alt="">        <!-- decorativa -->
<figure>
    <img src="img/local.jpg" alt="Interior del café con mesas de madera">
    <figcaption>Nuestro local en Malasaña</figcaption>
</figure>
<a href="index.html"><img src="img/logo.svg" alt="Café Malasaña - Volver al inicio"></a>
```

## Ejemplo mínimo

El HTML de arriba con un `src` equivocado a propósito.

Cómo verificarlo: sale el texto del `alt` en lugar de la imagen; el validador marca cualquier `img` sin `alt`.

## Errores encontrados

- `alt="imagen"` o `alt="foto1.jpg"`: no describe nada. Buen `alt`: "Logotipo de la Comunidad de Madrid".
- Quitar el `alt` en las decorativas: va vacío, no ausente.
- Imágenes sin `width`/`height`: la página salta al cargar.

## Cuándo usarlo frente a alternativas

- `img` para imágenes que son contenido; fondo con CSS para lo decorativo ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Fondos-Y-Degradados|fondos]]).

## Preguntas de repaso
¿Qué `alt` lleva una imagen decorativa?;;`alt=""`: vacío, pero presente.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Enlaces-Y-Rutas|Enlaces y rutas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Accesibilidad-Basica|Accesibilidad básica]]
