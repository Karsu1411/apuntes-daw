---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Orden LoVe HAte: :link, :visited, :hover (:focus), :active; nunca quitar el outline del foco sin alternativa; un enlace-botón usa display: inline-block"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.4"
aliases: ["Estados de enlace (CSS)"]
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

# Estados de enlace

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Un enlace tiene cinco estados: **`:link`** (sin visitar), **`:visited`** (visitado), **`:hover`** (ratón encima), **`:focus`** (foco del teclado) y **`:active`** (al pulsar). Se escriben en el orden **LoVe HAte** (Link, Visited, Hover, Active), con `:focus` junto a `:hover`, para que la cascada no los pise.

## Sintaxis

```css
a:link    { color: #6F4E37; }
a:visited { color: #8B5E3C; }
a:hover   { text-decoration: underline; }
a:focus   { outline: 3px solid #F28C28; }
a:active  { color: #D9741A; }

.boton { display: inline-block; padding: 12px 24px; background: #F28C28;
         color: #16213E; text-decoration: none; font-weight: 700; border-radius: 8px; }
.boton:hover { background: #D9741A; }
```

## Ejemplo mínimo

```html
<a class="boton" href="#reservar">Reservar mesa</a>
```
Con el CSS de `.boton` de arriba. Cómo verificarlo: recorre la página con Tab: el foco tiene que verse siempre; pasa el ratón y cambia el fondo.

## Errores encontrados

- **`outline: none` sin alternativa:** quien navega con teclado no sabe dónde está (accesibilidad).
- **Orden cambiado** (`:hover` antes de `:visited`): el `:hover` no se ve en los enlaces visitados.
- **Enlace-botón con `display: inline`:** el padding vertical no empuja y no admite ancho; va con `inline-block`.

## Cuándo usarlo frente a alternativas

- `<a>` con aspecto de botón cuando **navega**; `<button>` cuando hace una acción (enviar, abrir un menú).

## Preguntas de repaso
Orden de los estados de un enlace y regla para recordarlo;;LoVe HAte: `:link`, `:visited`, `:hover` (y `:focus`), `:active`.
¿Por qué un enlace con aspecto de botón lleva `display: inline-block`?;;Porque un `<a>` es `inline` y no admite ancho ni padding vertical; `inline-block` se los da sin romper la línea.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Pseudoclases-Y-Pseudoelementos|Pseudoclases y pseudoelementos]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Display|Display]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 39, 40
