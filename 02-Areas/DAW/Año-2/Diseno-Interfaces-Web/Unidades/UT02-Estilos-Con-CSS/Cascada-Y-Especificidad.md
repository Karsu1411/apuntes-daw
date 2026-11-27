---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Si varias reglas chocan gana, por este orden: !important, la más específica (en línea > id > clase > etiqueta) y, a igualdad, la que está más abajo"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.1"
aliases: ["Cascada (CSS)"]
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

# Cascada y especificidad

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

A un elemento le pueden llegar varias reglas que se contradicen. La **cascada** decide cuál gana con tres criterios, en orden: **importancia** (`!important` gana a todo; conviene evitarlo), **especificidad** (gana el selector más concreto: en línea > id > clase > etiqueta) y **orden** (a igualdad, la que está más abajo).

*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

```css
p       { color: black; }   /* etiqueta: (0,0,1) */
.aviso  { color: orange; }  /* clase:    (0,1,0) */
#alerta { color: red; }     /* id:       (1,0,0) */
p { color: blue !important; }  /* gana incluso al id */
```

## Ejemplo mínimo

```html
<p class="aviso">Caso 1</p>
<p class="aviso" id="alerta">Caso 2</p>
```
```css
p       { color: black; }
.aviso  { color: orange; }
#alerta { color: red; }
```
Cómo verificarlo: caso 1 naranja (la clase gana a la etiqueta), caso 2 rojo (el id gana). En F12 → Estilos, las declaraciones **tachadas** son las que han perdido. La puntuación de un selector se ve en specificity.keegan.st.

## Errores encontrados

- **`!important` para "arreglar" algo:** casi siempre la especificidad está mal planteada. Mejor ajustar el selector.
- Pensar que una regla escrita después gana siempre: solo si la especificidad empata.
- El estilo en línea gana a cualquier hoja (salvo `!important`) y luego cuesta redefinirlo ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Formas-De-Aplicar-CSS|formas de aplicar CSS]]).

## Cuándo usarlo frente a alternativas

- Para cambiar un estilo: subir un poco la especificidad (`.tarjeta.destacada`) o poner la regla después; no `!important` ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Reset-Y-Redefinir-Estilos|redefinir estilos]]).

## Preguntas de repaso
Los tres criterios de la cascada, en orden;;1. Importancia (`!important`). 2. Especificidad (en línea > id > clase > etiqueta). 3. Orden: a igualdad, gana la de más abajo.
`p { color: blue !important; }` y `#alerta { color: red; }` sobre `<p id="alerta">`: ¿de qué color sale?;;Azul: `!important` gana incluso a un id.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Herencia|Herencia]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Reset-Y-Redefinir-Estilos|Reset y redefinir estilos]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Validacion-De-CSS|Validación y herramientas]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 10, 11
