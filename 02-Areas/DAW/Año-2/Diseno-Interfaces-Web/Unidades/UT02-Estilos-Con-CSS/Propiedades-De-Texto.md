---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "font-family (con alternativa), font-weight, font-style, text-transform, letter-spacing, text-decoration, line-height 1.5 y text-align"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.4"
aliases: ["Texto (CSS)"]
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

# Propiedades de texto

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Las propiedades de texto dan aspecto al contenido: la familia tipográfica (siempre con una genérica de reserva), el peso, la cursiva, mayúsculas, el espaciado entre letras, el subrayado, el **interlineado** (`line-height`, recomendado en torno a 1.5) y la alineación. Se heredan ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Herencia|herencia]]).

## Sintaxis

```css
h1 {
  font-family: Georgia, serif;   /* alternativa genérica al final */
  font-weight: 700;
  font-style: italic;
  text-transform: uppercase;
  letter-spacing: 0.1em;
}
p { line-height: 1.5; text-align: left; }
a { text-decoration: underline; }
```

## Ejemplo mínimo

```html
<h1>Café Malasaña</h1>
<p>Un buen café empieza por un buen grano. Elegimos cada origen con cuidado.</p>
```
```css
h1 { font-family: Georgia, serif; text-transform: uppercase; letter-spacing: 0.1em; }
p  { line-height: 1.5; max-width: 60ch; }
```
Cómo verificarlo: cambia `line-height` a 1 y a 2.2 y compara cuál se lee mejor.

## Errores encontrados

- **`font-family` sin genérica** (`serif`, `sans-serif`): si la fuente no carga, el navegador elige cualquiera. El validador lo marca como aviso.
- **`text-align: justify` en columnas estrechas:** deja "ríos" de espacios; dificulta la lectura (accesibilidad).

## Cuándo usarlo frente a alternativas

- Tipografía y color base en `body`; `line-height` sin unidad (1.5) para que escale con la letra.

## Preguntas de repaso
¿Qué interlineado se recomienda y por qué sin unidad?;;`line-height: 1.5`; sin unidad escala con el tamaño de letra de cada elemento.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Herencia|Herencia]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estados-De-Enlace|Estados de enlace]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Unidades-De-Medida|Unidades de medida]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 37, 38
