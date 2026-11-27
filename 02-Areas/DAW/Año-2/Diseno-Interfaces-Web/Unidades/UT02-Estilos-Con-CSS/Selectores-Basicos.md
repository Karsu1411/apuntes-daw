---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Etiqueta (p), clase (.aviso, reutilizable), id (#menu, único), universal (*) y agrupación (h1, h2); para dar estilo, casi siempre una clase"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.1"
aliases: ["Selectores básicos (CSS)"]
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

# Selectores básicos

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

El **selector** dice a qué elementos se aplica una regla. Los básicos eligen por tipo de etiqueta, por clase (atributo `class`, se puede repetir) o por identificador (atributo `id`, único en la página); el universal elige todos y la agrupación aplica la misma regla a varios selectores.

## Sintaxis

```css
p        { … }   /* etiqueta: todos los <p> */
.aviso   { … }   /* clase: los que tienen class="aviso" */
#menu    { … }   /* id: el único elemento con id="menu" */
*        { … }   /* universal: todos los elementos */
h1, h2   { … }   /* agrupación: los de la lista, separados por comas */
```

## Ejemplo mínimo

```html
<p>Normal</p>
<p class="aviso">Aviso</p>
<nav id="menu">Menú</nav>
```
```css
.aviso { color: #D9741A; font-weight: 700; }
#menu  { background: #16213E; color: white; }
```
Cómo verificarlo: solo el segundo párrafo sale naranja; añade `class="aviso"` a otro elemento y también cambia.

## Errores encontrados

- **Estilizar con id:** pesa mucho en la [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Cascada-Y-Especificidad|cascada]] y no se reutiliza. El id queda para enlaces internos (`#seccion`) y para `<label for>`.
- Olvidar el punto de la clase (`aviso { }` busca una etiqueta `<aviso>`).

## Cuándo usarlo frente a alternativas

- **Clase** para dar estilo (se reutiliza). **Etiqueta** para estilos generales (`body`, `a`). **Id** casi nunca en CSS.

## Preguntas de repaso
¿Clase o id para dar estilo y por qué?;;Clase: se puede repetir y pesa menos en la especificidad. El id es único y queda para enlaces internos y formularios.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Combinadores-Y-Atributos|Combinadores y atributos]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Pseudoclases-Y-Pseudoelementos|Pseudoclases y pseudoelementos]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Nombrar-Clases-Y-BEM|Nombrar clases y BEM]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 6
