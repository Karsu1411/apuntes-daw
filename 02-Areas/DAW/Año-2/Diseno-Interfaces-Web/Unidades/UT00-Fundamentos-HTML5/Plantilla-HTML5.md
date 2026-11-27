---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "<!DOCTYPE html>, html lang=\"es\", head con meta charset UTF-8, viewport y title, y body con todo lo visible; index.html es la portada"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.1"
aliases: ["Plantilla base (HTML5)"]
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

# Plantilla de HTML5

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

Toda página parte de la **plantilla base**. `<!DOCTYPE html>` va en la primera línea y **no es una etiqueta**, es una declaración (documento HTML5). `html` es la raíz; `lang="es"` ayuda a lectores de pantalla y buscadores. En el `head`: `charset="UTF-8"` (tildes y ñ bien), `viewport` (adaptarse al móvil) y `title` (texto de la pestaña y de Google). Todo lo visible va en el `body`. `index.html` es la portada por convenio: el archivo que sirve un servidor cuando se pide una carpeta.

## Sintaxis

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi página</title>
</head>
<body>
    <!-- lo visible -->
</body>
</html>
```

## Ejemplo mínimo

Quita la línea del `charset` y escribe "Año de diseño" en el `body`.

Cómo verificarlo: las tildes y la ñ salen como `Ã±`; al volver a ponerla, bien. En Neovim, el snippet `html5`; en VS Code, `!` + Tab (y cambiar `lang="en"` por `"es"`).

## Errores encontrados

- **Contenido visible dentro del `head`.**
- **`head` en lugar de `header`** (error de la Práctica 1: son cosas distintas).
- Dejar `lang="en"` de la plantilla del editor.

## Cuándo usarlo frente a alternativas

- En todas las páginas de cualquier módulo (DIW, DWEC, DWES).

## Preguntas de repaso
Escribe de memoria la plantilla base de HTML5 (solo `head` y `body` vacío)
?
`<!DOCTYPE html>` · `<html lang="es">` · `<head>` con `<meta charset="UTF-8">`, `<meta name="viewport" content="width=device-width, initial-scale=1.0">` y `<title>` · `<body></body>` · `</html>`
¿`<!DOCTYPE html>` es una etiqueta?;;No: es una declaración que dice al navegador que el documento es HTML5. Va en la primera línea.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Anatomia-De-Etiquetas|Anatomía de etiquetas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Viewport|Etiqueta viewport (UT02)]]
