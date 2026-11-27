---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "transition hace suave el paso de un estado a otro (propiedad y duración); con moderación y respetando prefers-reduced-motion"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.5"
aliases: ["transition (CSS)"]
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

# Transiciones

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Una **transición** hace que el cambio entre dos estados (por ejemplo, normal y `:hover`) sea suave en lugar de brusco. Se indica qué propiedad cambia y cuánto dura. A algunas personas el movimiento les molesta o marea: se respeta su preferencia con `@media (prefers-reduced-motion: reduce)`.

*[imagen no publicada]*

## Sintaxis

```css
.tarjeta { transition: transform 0.2s; }
.tarjeta:hover { transform: translateY(-4px); }

@media (prefers-reduced-motion: reduce) {
  .tarjeta { transition: none; }
}
```

## Ejemplo mínimo

```html
<article class="tarjeta">Espresso</article>
```
```css
.tarjeta { padding: 24px; box-shadow: 0 2px 8px rgba(0,0,0,.15); transition: transform 0.2s, box-shadow 0.2s; }
.tarjeta:hover { transform: translateY(-4px); box-shadow: 0 10px 25px rgba(0,0,0,.15); }
```
Cómo verificarlo: al pasar el ratón la tarjeta sube suavemente. F12 → Renderizado → "Emular prefers-reduced-motion": sin animación.

## Errores encontrados

- `transition` puesta solo en `:hover`: la animación va al entrar pero vuelve de golpe al salir. Va en el estado normal.
- `transition: all`: anima propiedades que no quieres y gasta más.
- Ignorar `prefers-reduced-motion` (accesibilidad).

## Cuándo usarlo frente a alternativas

- Transiciones cortas (0,15–0,3 s) en estados de interacción; animaciones largas o decorativas, con moderación.

## Preguntas de repaso
¿Dónde se pone `transition`, en el estado normal o en `:hover`, y por qué?;;En el estado normal: así la transición vale al entrar y al salir del `:hover`.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Bordes-Y-Sombras|Bordes y sombras]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|Media queries]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 49
