---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\"> hace que el móvil use su ancho real; sin ella finge medir unos 980 px, todo sale diminuto y las media queries fallan"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.9"
aliases: ["meta viewport (HTML)"]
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

# Etiqueta viewport

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Primer ingrediente del diseño responsive. Sin la etiqueta **viewport**, el móvil finge ser una pantalla de ordenador (unos 980 px de ancho) y encoge la página entera: todo sale diminuto y las [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|media queries]] no funcionan como se espera. Con ella, usa el ancho real de su pantalla. Ya está en la plantilla de la UT0.

*[imagen no publicada]*

## Sintaxis

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

## Ejemplo mínimo

Abre tu página con la barra de dispositivos (Ctrl + Mayús + M) en un iPhone, primero con la etiqueta y luego borrándola.

Cómo verificarlo: sin ella, el texto sale diminuto y no se aplica la media query del móvil.

## Errores encontrados

- Olvidarla en páginas nuevas que no salen de la plantilla.
- Añadir `user-scalable=no` o `maximum-scale=1`: impide hacer zoom (accesibilidad).

## Cuándo usarlo frente a alternativas

- En todas las páginas, siempre, en el `<head>`.

## Preguntas de repaso
¿Qué pasa en un móvil si falta la etiqueta viewport?;;Finge medir unos 980 px y encoge la página: todo sale diminuto y las media queries no funcionan como se espera.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|Media queries]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Mobile-First|Mobile first]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 20
