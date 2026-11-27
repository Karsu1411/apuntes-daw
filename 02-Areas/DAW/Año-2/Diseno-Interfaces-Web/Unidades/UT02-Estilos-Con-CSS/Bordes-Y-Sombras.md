---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "border-radius redondea esquinas (50% hace un círculo); box-shadow: desplazamiento X, desplazamiento Y, desenfoque y color, con rgba() para que sea semitransparente"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.5"
aliases: ["border-radius y box-shadow (CSS)"]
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

# Bordes redondeados y sombras

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

`border-radius` redondea las esquinas de una caja (con `50%` en una caja cuadrada sale un círculo). `box-shadow` añade una sombra con cuatro valores: desplazamiento horizontal, desplazamiento vertical, desenfoque y color; con `rgba()` el color es semitransparente y la sombra parece real.

## Sintaxis

```css
.tarjeta { border-radius: 12px; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15); }
.avatar  { width: 80px; height: 80px; border-radius: 50%; }   /* círculo */
```

## Ejemplo mínimo

```html
<article class="tarjeta">Cold brew</article>
```
```css
.tarjeta { padding: 24px; border-radius: 12px; box-shadow: 0 10px 25px rgba(0, 0, 0, 0.15); }
```
Cómo verificarlo: en F12, el editor de sombras (icono junto a `box-shadow`) deja mover el desplazamiento y el desenfoque.

## Errores encontrados

- Sombras negras opacas (`#000`): quedan duras; mejor `rgba` con poca opacidad.
- `border-radius: 50%` en una caja no cuadrada: sale un óvalo.

## Cuándo usarlo frente a alternativas

- Sombra suave para separar tarjetas del fondo; generadores como CSSmatic para probar valores.

## Preguntas de repaso
Los cuatro valores de `box-shadow: 0 2px 8px rgba(0,0,0,.15)`;;Desplazamiento X, desplazamiento Y, desenfoque y color (semitransparente con `rgba`).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Transiciones|Transiciones]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Fondos-Y-Degradados|Fondos y degradados]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 48
