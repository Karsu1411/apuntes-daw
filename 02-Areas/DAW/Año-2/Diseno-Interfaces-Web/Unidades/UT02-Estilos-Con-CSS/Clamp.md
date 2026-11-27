---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "clamp(mínimo, ideal, máximo): el tamaño crece con la pantalla (ideal en vw) sin bajar del mínimo ni pasar del máximo, sin media queries ni saltos"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.9"
aliases: ["clamp() (CSS)"]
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

# Textos fluidos con clamp()

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

`clamp(mínimo, ideal, máximo)` da un valor que **crece con la pantalla** (el ideal, normalmente en `vw`) pero **nunca baja del mínimo ni pasa del máximo**. Con él, los textos se adaptan solos y de forma continua, sin media queries ni saltos bruscos en los breakpoints.

## Sintaxis

```css
h1 { font-size: clamp(1.75rem, 5vw, 3rem); }
```

## Ejemplo mínimo

```html
<h1>Café Malasaña</h1>
```
```css
h1 { font-size: clamp(1.75rem, 5vw, 3rem); }
```
Cómo verificarlo: en F12 → Calculado, a 360 px el tamaño es 28 px (el mínimo, 1,75 rem); a 768 px, 38,4 px (5 vw); a 1400 px, 48 px (el máximo, 3 rem).

## Errores encontrados

- Ideal solo en `vw` sin mínimo: en el móvil el texto queda ilegible y no responde al zoom (accesibilidad). Por eso el mínimo en `rem`.

## Cuándo usarlo frente a alternativas

- `clamp()` para títulos y espaciados fluidos; media queries cuando cambia la **estructura** (columnas, menú).

## Preguntas de repaso
¿Qué hace `font-size: clamp(1.75rem, 5vw, 3rem)`?;;Usa 5 vw (crece con la pantalla), pero nunca menos de 1,75 rem ni más de 3 rem.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Unidades-De-Medida|Unidades de medida]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|Media queries]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 27
