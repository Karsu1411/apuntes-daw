---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "Etiqueta (<p>), elemento (apertura + contenido + cierre), atributo (nombre=\"valor\" en la apertura), etiqueta vacía (img, br, input) y anidamiento: la última que se abre es la primera que se cierra"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.0–0.1"
aliases: ["Etiquetas, elementos y atributos (HTML)"]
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

# Anatomía de etiquetas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

Una **etiqueta** es una palabra clave entre `<` y `>`; casi todas van por parejas (apertura y cierre con `/`). Un **elemento** es apertura + contenido + cierre. Un **atributo** es información extra en la etiqueta de apertura, `nombre="valor"`, siempre con comillas. Una **etiqueta vacía** no tiene contenido ni cierre (`img`, `br`, `hr`, `input`, `meta`). Al **anidar**, la última que se abre es la primera que se cierra, y la de dentro es hija de la de fuera.

## Sintaxis

```html
<a href="contacto.html">Contacto</a>   <!-- elemento con un atributo -->
<img src="logo.png" alt="Logotipo">    <!-- etiqueta vacía -->
<p>Texto <strong>importante</strong></p>   <!-- anidamiento correcto -->
<!-- comentario: el navegador lo ignora -->
```

## Ejemplo mínimo

```html
<p>Visita <a href="https://www.w3.org">el W3C</a> para <em>validar</em>.</p>
```
Cómo verificarlo: en F12 → Elementos se ve el árbol: `a` y `em` son hijos del `p`.

## Errores encontrados

- **Etiquetas cruzadas:** `<p><strong>…</p></strong>`.
- **Atributos sin comillas** (`lang=es`) o etiquetas en mayúsculas: el validador los marca o son mala práctica.
- No cerrar etiquetas: errores en cadena (errores de la Práctica 1).

## Cuándo usarlo frente a alternativas

- Toda etiqueta con contenido se cierra; las vacías no llevan cierre ni hace falta la barra final.

## Preguntas de repaso
Etiqueta vacía;;;Etiqueta sin contenido ni cierre, como `img`, `br`, `hr`, `input` o `meta`.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Plantilla-HTML5|Plantilla de HTML5]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Validador-Y-Buenas-Practicas|Validador y buenas prácticas]]
