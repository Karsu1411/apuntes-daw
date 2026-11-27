---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Las clases se nombran por lo que el elemento ES, no por cómo se ve (.aviso, no .rojo), en minúsculas con guiones; BEM: bloque, bloque__elemento y bloque--modificador"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.7"
aliases: ["BEM (CSS)"]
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

# Nombrar clases y BEM

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Una **clase** es un estilo con nombre que se reutiliza; un elemento puede tener varias (`class="boton boton-acento"`). El nombre debe decir **qué es**, no cómo se ve: si mañana el aviso es azul, `.rojo` ya no tiene sentido. **BEM** (Bloque, Elemento, Modificador) es una convención muy extendida: `.tarjeta` (bloque), `.tarjeta__titulo` (elemento, con dos guiones bajos) y `.tarjeta--destacada` (modificador, con dos guiones).

## Sintaxis

```css
.boton        { padding: 12px 24px; border-radius: 8px; }
.boton-acento { background: #F28C28; }
.tarjeta            { … }   /* bloque */
.tarjeta__titulo    { … }   /* elemento */
.tarjeta--destacada { … }   /* modificador */
```

## Ejemplo mínimo

```html
<article class="tarjeta tarjeta--destacada">
  <img class="tarjeta__imagen" src="capuchino.jpg" alt="Capuchino">
  <h3 class="tarjeta__titulo">Capuchino</h3>
</article>
```
Cómo verificarlo: cada clase dice a qué pieza pertenece; quitando `tarjeta--destacada` vuelve a ser una tarjeta normal sin tocar el resto.

## Errores encontrados

- Nombres por aspecto o posición: `.rojo`, `.grande`, `.izquierda`, `.caja2`.
- Mayúsculas, guiones bajos sueltos o tildes: `BotonAcento`, `boton_acento`, `tarjeta café`. Va `boton-acento`.

## Cuándo usarlo frente a alternativas

- Clases con nombre de lo que son siempre; BEM cuando el proyecto crece o trabaja un equipo.

## Preguntas de repaso
Las tres piezas de BEM con un ejemplo;;Bloque `.tarjeta`, elemento `.tarjeta__titulo` (dos guiones bajos) y modificador `.tarjeta--destacada` (dos guiones).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Organizacion-Del-CSS|Organización del CSS]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Selectores-Basicos|Selectores básicos]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 4, 5, 6
