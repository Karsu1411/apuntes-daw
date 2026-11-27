---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "rel=\"alternate stylesheet\" deja elegir otra hoja en el menú del navegador (solo Firefox); media=\"print\" o @media print da una hoja para imprimir; hoy lo más usado es prefers-color-scheme"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.6"
aliases: ["Hojas alternativas (CSS)"]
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

# Hojas alternativas y de impresión

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Un mismo HTML puede tener varios aspectos. Tres formas: **`rel="alternate stylesheet"`** (el usuario elige otra hoja en Ver → Estilo de página; hoy solo lo ofrece Firefox), **`media="print"`** (una hoja que solo se aplica al imprimir; muy útil) y **`@media (prefers-color-scheme)`** (la web se adapta sola al modo claro u oscuro del sistema; la más usada hoy, ver [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Variables-CSS|variables CSS]]).

*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

```html
<link rel="stylesheet" href="css/estilos.css" title="Claro">
<link rel="alternate stylesheet" href="css/oscuro.css" title="Oscuro">
<link rel="stylesheet" href="css/impresion.css" media="print">
```
```css
@media print {
  nav, footer { display: none; }
  body { background: white; color: black; }
}
```

## Ejemplo mínimo

```css
@media print {
  nav, footer, .boton { display: none; }
  a::after { content: " (" attr(href) ")"; }
}
```
Cómo verificarlo: Ctrl + P muestra la vista previa sin menú ni pie y con la dirección de cada enlace.

## Errores encontrados

- Contar con `alternate stylesheet` para el modo oscuro: Chrome y Edge no ofrecen el menú. Mejor `prefers-color-scheme`.
- Imprimir con fondos oscuros: gasta tinta y a veces no se imprime; en `@media print`, fondo blanco y texto negro.

## Cuándo usarlo frente a alternativas

- `@media print` en cualquier web con contenido que se imprima (cartas, facturas, apuntes); `prefers-color-scheme` para el tema oscuro.

## Preguntas de repaso
Dos formas de dar estilos solo para imprimir;;`<link rel="stylesheet" href="impresion.css" media="print">` o, en el mismo CSS, `@media print { … }`.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Variables-CSS|Variables CSS y modo oscuro]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|Media queries]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 52, 53, 54, 55
