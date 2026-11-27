---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Una pseudoclase (:) elige un elemento en un estado o posición (:hover, :focus, :first-child, :nth-child(even)); un pseudoelemento (::) elige una parte o añade contenido (::before)"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.1"
aliases: ["Pseudoclases (CSS)"]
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

# Pseudoclases y pseudoelementos

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Una **pseudoclase** (un `:`) elige un elemento **en cierto estado o posición**: con el ratón encima, con el foco, el primero de su padre, las filas pares. Un **pseudoelemento** (dos `::`) elige **una parte** del elemento o **añade contenido** sin tocar el HTML.

## Sintaxis

```css
a:hover              { … }  /* ratón encima */
input:focus          { … }  /* foco del teclado */
li:first-child       { … }  /* primer hijo de su padre */
tr:nth-child(even)   { … }  /* filas pares (cebra); odd = impares */
.nuevo::before       { content: "★ "; }  /* contenido antes */
```

## Ejemplo mínimo

```html
<ul>
  <li class="nuevo">Espresso</li>
  <li>Capuchino</li>
  <li>Cold brew</li>
</ul>
```
```css
li:first-child  { font-weight: 700; }
.nuevo::before  { content: "★ "; color: #F28C28; }
li:hover        { background: #FFE9CC; }
```
Cómo verificarlo: Espresso sale en negrita con estrella; el fondo cambia al pasar el ratón por cada fila. En F12 → Estilos, `:hov` fuerza el estado `:hover`.

## Errores encontrados

- `::before` sin `content`: no aparece nada; `content` es obligatorio (aunque sea `""`).
- Contenido importante en `::before`: los lectores de pantalla no siempre lo leen. Solo para adornos.
- `:focus` sin estilo visible tras quitar el `outline`: quien navega con teclado se pierde ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estados-De-Enlace|estados de enlace]]).

## Cuándo usarlo frente a alternativas

- Pseudoclase para estados e interacción sin JavaScript; pseudoelemento para adornos que no deben estar en el HTML.

## Preguntas de repaso
Diferencia entre pseudoclase y pseudoelemento;;Pseudoclase (`:`) elige un elemento en un estado o posición (`:hover`, `:nth-child`); pseudoelemento (`::`) elige una parte o añade contenido (`::before`).
Selector de las filas pares de una tabla;;`tr:nth-child(even)` (impares: `odd`).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estados-De-Enlace|Estados de enlace]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estilos-De-Tablas|Estilos de tablas]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 8
