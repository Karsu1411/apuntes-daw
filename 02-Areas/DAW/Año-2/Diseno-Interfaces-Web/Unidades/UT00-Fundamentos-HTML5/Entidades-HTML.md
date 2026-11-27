---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "Códigos para caracteres reservados o especiales: &lt; &gt; &amp; &copy; &nbsp; (espacio que no se parte); con UTF-8, tildes y ñ se escriben tal cual"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.2"
aliases: ["Entidades (HTML)"]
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

# Entidades HTML

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

Una **entidad** es un código que representa un carácter reservado o especial: `&lt;` (`<`), `&gt;` (`>`), `&amp;` (`&`), `&copy;` (©) y `&nbsp;` (espacio que no se parte). Empiezan por `&` y terminan en `;`. Con `charset="UTF-8"`, las tildes y la ñ se escriben tal cual.

## Sintaxis

```html
<p>La etiqueta &lt;p&gt; es un párrafo.</p>
<p>Pérez &amp; Hijos</p>
<p><small>&copy; 2026 Café Malasaña</small></p>
<p>Precio: 10&nbsp;€</p>
```

## Ejemplo mínimo

El HTML de arriba.

Cómo verificarlo: el primer párrafo muestra `<p>` como texto en lugar de crear un párrafo; estrecha la ventana y "10 €" no se separa.

## Errores encontrados

- **`&copy` sin `;`** (error de la Práctica 1).
- Un `&` suelto: el validador avisa "`&` did not start a character reference".

## Cuándo usarlo frente a alternativas

- Entidades para `<`, `>` y `&` en el texto, el © y espacios que no deben partirse; el resto de caracteres, tal cual con UTF-8.

## Preguntas de repaso
¿Qué entidad evita que "10 €" se parta en dos líneas?;;`&nbsp;` (espacio que no se parte): `10&nbsp;€`.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-De-Texto|Etiquetas de texto]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Validador-Y-Buenas-Practicas|Validador]]
