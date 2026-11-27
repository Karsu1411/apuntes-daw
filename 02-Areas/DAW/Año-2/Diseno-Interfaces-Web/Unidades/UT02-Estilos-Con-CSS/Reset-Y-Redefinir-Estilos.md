---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Cuatro casos: el estilo por defecto de una etiqueta (regla propia), reiniciarlo todo (reset o normalize.css), una regla propia anterior (cascada) y un framework (tu CSS después)"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.6"
aliases: ["Reset y redefinir estilos (CSS)"]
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

# Reset y redefinir estilos

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

**Redefinir** es cambiar un estilo que ya existe. Hay cuatro casos: el **estilo por defecto** del navegador para una etiqueta (se pisa con una regla propia: `h1 { font-size: 2.5rem; }`); **reiniciarlo todo** (un *reset*, o `normalize.css`, que en lugar de borrar iguala los navegadores); **una regla propia anterior** (una posterior o más específica la cambia, por la [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Cascada-Y-Especificidad|cascada]]); y **un framework** (el CSS propio se carga después, para ganar el empate).

*[imagen no publicada]*

## Sintaxis

```css
/* reset mínimo */
* { margin: 0; padding: 0; box-sizing: border-box; }

.tarjeta           { background: white; padding: 16px; }
.tarjeta.destacada { background: #FFE9CC; }   /* más específica */
.tarjeta           { padding: 24px; }         /* posterior: gana el empate */
```

## Ejemplo mínimo

```html
<article class="tarjeta">Normal</article>
<article class="tarjeta destacada">Destacada</article>
```
Con el CSS de arriba. Cómo verificarlo: las dos tienen 24 px de relleno (regla posterior); solo la segunda tiene fondo crema (más específica). En F12, el primer `padding: 16px` sale tachado.

## Errores encontrados

- **`!important` para redefinir:** casi siempre señal de que la especificidad está mal planteada.
- Reset que quita el `outline` del foco: rompe la navegación con teclado.

## Cuándo usarlo frente a alternativas

- Reset pequeño propio o `normalize.css` al principio del CSS; para redefinir, subir especificidad o poner la regla después.

## Preguntas de repaso
Diferencia entre un reset y `normalize.css`;;El reset borra los estilos del navegador (márgenes, rellenos...); `normalize.css` los mantiene pero los iguala entre navegadores.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Cascada-Y-Especificidad|Cascada y especificidad]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Bootstrap-Componentes|Bootstrap: componentes y personalización]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 57, 58
