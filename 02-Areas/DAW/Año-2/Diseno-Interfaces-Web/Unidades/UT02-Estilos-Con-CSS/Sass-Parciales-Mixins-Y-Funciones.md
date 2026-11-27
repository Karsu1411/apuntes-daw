---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Los parciales (_nombre.scss) no generan CSS propio y se reúnen con @use (no @import, en desuso); @mixin/@include reutiliza bloques con parámetros y @content; @function devuelve un valor"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.11"
aliases: ["Sass (mixins y @use)"]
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

# Sass: parciales, mixins y funciones

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Sass deja **dividir el CSS en archivos**: los **parciales** empiezan por `_` (no generan un CSS propio) y se reúnen en el archivo principal con **`@use`** (`as *` permite usar sus variables sin prefijo; `@import` está en desuso). Un **mixin** es un bloque reutilizable con parámetros: se define con `@mixin`, se usa con `@include`, y `@content` es lo que se pone entre llaves al usarlo. Con **`@function`** se crean funciones que devuelven un valor.

*[imagen no publicada]*

## Sintaxis

```scss
// estilos.scss
@use 'variables' as *;     // _variables.scss
@use 'mixins' as *;        // _mixins.scss
@use 'componentes';        // _componentes.scss

// _mixins.scss
@mixin desde($ancho) {
  @media (min-width: $ancho) { @content; }
}
@mixin boton($fondo) {
  padding: 12px 24px;
  background: $fondo;
}
@function espacio($n) {
  @return $n * $espacio;
}
```

## Ejemplo mínimo

```scss
.tarjetas {
  display: grid;
  gap: espacio(2);
  @include desde(768px) { grid-template-columns: repeat(2, 1fr); }
}
.boton-acento { @include boton($color-acento); }
```
compila a:
```css
.tarjetas { display: grid; gap: 16px; }
@media (min-width: 768px) {
  .tarjetas { grid-template-columns: repeat(2, 1fr); }
}
.boton-acento { padding: 12px 24px; background: #F28C28; }
```
Cómo verificarlo: en sass-lang.com/playground, cambia `desde(768px)` por `desde(992px)` y mira la media query generada.

## Errores encontrados

- **`@import` en lugar de `@use`:** en desuso en Sass.
- **Parcial sin el `_`:** genera un `.css` suelto que no se usa.
- Olvidar `as *`: las variables hay que usarlas con prefijo (`variables.$color-primario`).

## Cuándo usarlo frente a alternativas

- Un parcial por sección del CSS ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Organizacion-Del-CSS|organización del CSS]]); mixin para patrones repetidos (media queries, botones); función para cálculos (escala de espaciados).

## Preguntas de repaso
¿Qué es un parcial de Sass y cómo se incluye?;;Un archivo que empieza por `_` (no genera CSS propio) y se reúne en el principal con `@use 'nombre';`.
Para qué sirven `@mixin`, `@include` y `@content`;;`@mixin` define un bloque reutilizable con parámetros, `@include` lo usa y `@content` es lo que se pone entre llaves al usarlo.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Sass-Variables-Y-Anidamiento|Sass: variables y anidamiento]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|Media queries]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 49, 50, 51
