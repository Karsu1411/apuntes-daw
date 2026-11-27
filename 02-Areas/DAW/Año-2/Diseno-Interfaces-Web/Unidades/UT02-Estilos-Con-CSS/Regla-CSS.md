---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Una regla de CSS es selector + llaves con declaraciones propiedad: valor; terminadas en punto y coma; si una está mal escrita, el navegador la ignora sin avisar"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.1"
aliases: ["Regla de CSS (DIW)"]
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

# Regla de CSS

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

HTML pone el contenido y CSS (*Cascading Style Sheets*, hojas de estilo en cascada) el aspecto. Una **regla** tiene un **selector** (a qué elementos se aplica) y, entre llaves, **declaraciones**: una **propiedad** (qué se cambia) y un **valor** (cómo), separados por dos puntos y terminados en punto y coma.

No hay «CSS4»: desde CSS3 el lenguaje está dividido en **módulos** que avanzan cada uno a su ritmo, y lo nuevo se llama sin más **CSS moderno**: [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Variables-CSS|variables]] (`var(--color)`), Grid y Flexbox, [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Clamp|clamp()]] para tamaños fluidos, `:has()` (estilar un padre según sus hijos), anidamiento nativo (reglas dentro de reglas, como en [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Sass-Variables-Y-Anidamiento|Sass]]) y *container queries* (estilos según el tamaño del contenedor, no de la pantalla).

*[imagen no publicada]*

## Sintaxis

```css
p {                     /* selector */
    color: #16213E;     /* declaración: propiedad: valor; */
    font-size: 16px;
}
/* esto es un comentario */
```

## Ejemplo mínimo

```html
<p>Café de especialidad en el centro de Madrid.</p>
```
```css
p { color: #6F4E37; font-size: 18px; }
```
Cómo verificarlo: el párrafo sale marrón y más grande. Borra un punto y coma y mira en F12 → Estilos qué declaración deja de aplicarse.

## Errores encontrados

- **Falta un `;` o una llave:** el navegador ignora la declaración (o el resto de la regla) **sin avisar**. Por eso existe el [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Validacion-De-CSS|validador]].
- Comentarios con `//`: en CSS no existen; solo `/* ... */`.

## Cuándo usarlo frente a alternativas

- Antes de usar una novedad de CSS moderno, comprobar en [caniuse.com](https://caniuse.com) si la admiten los navegadores de tus usuarios; si no, la alternativa clásica (por ejemplo, Sass para anidar).
- Toda la apariencia va en reglas de CSS, no en atributos de HTML (ver [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Formas-De-Aplicar-CSS|formas de aplicar CSS]]).

## Preguntas de repaso
Partes de una regla de CSS;;Selector (a qué elementos) y, entre llaves, declaraciones `propiedad: valor;` terminadas en punto y coma.
¿Existe CSS4? ¿Cómo se llama lo nuevo de CSS y qué hay que comprobar antes de usarlo?;;No: desde CSS3 el lenguaje se divide en módulos que evolucionan por separado y lo nuevo se llama «CSS moderno». Antes de usarlo, mirar en caniuse.com si lo admiten los navegadores de tus usuarios.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Selectores-Basicos|Selectores básicos]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Validacion-De-CSS|Validación de CSS]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 5, 17
