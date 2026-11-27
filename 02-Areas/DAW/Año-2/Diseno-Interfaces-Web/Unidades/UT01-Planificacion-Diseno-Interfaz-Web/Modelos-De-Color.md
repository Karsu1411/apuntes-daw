---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Las pantallas usan RGB (luz, aditivo) y la imprenta CMYK (tinta, sustractivo); en CSS: nombre, hexadecimal #RRGGBB, rgb() de 0 a 255 y hsl() con tono, saturación y luminosidad"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.2; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Color en CSS (DIW)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/diseno-web, flashcards/diw]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-visual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Modelos de color y notación en CSS

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

Las pantallas mezclan **luz**: modelo **RGB**, aditivo (todo al máximo, blanco). La imprenta mezcla **tintas**: CMYK, sustractivo. En web, siempre RGB. Un color tiene **tono** (posición en el círculo), **saturación** (intensidad) y **luminosidad** (0 % negro, 100 % blanco). En CSS se escribe con nombre (unos 140), hexadecimal, `rgb()` o `hsl()`; HSL separa las tres propiedades y es cómodo para variantes (para oscurecer un botón al pasar el ratón, se baja la luminosidad).

## Sintaxis

```css
color: orange;                    /* nombre */
color: #F28C28;                   /* #RRGGBB: F2=242, 8C=140, 28=40 */
color: rgb(242, 140, 40);         /* cada luz de 0 a 255 */
color: rgb(242 140 40 / 50%);     /* con transparencia */
color: hsl(30, 89%, 55%);         /* tono 0-360°, saturación, luminosidad */
```

## Ejemplo mínimo

```css
.boton       { background: hsl(30, 89%, 55%); }
.boton:hover { background: hsl(30, 89%, 45%); }   /* mismo tono, más oscuro */
```
Cómo verificarlo: en F12, el selector de color convierte entre HEX, RGB y HSL al hacer Mayús + clic en la muestra.

## Errores encontrados

- Esperar que un color de pantalla salga igual impreso: RGB y CMYK no coinciden.
- `#000000` es negro y `#FFFFFF` blanco (no al revés): más luz, más claro.

## Cuándo usarlo frente a alternativas

- HEX para copiar de la guía de estilo; HSL para generar variantes (hover, fondos suaves); `rgb()` con `/ 50%` para transparencias.

## Preguntas de repaso
¿Qué modelo de color usan las pantallas y por qué es aditivo?;;RGB: mezcla luz, y cuanta más luz, más claro (todo al máximo es blanco).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Armonias-Y-Psicologia-Del-Color|Armonías y psicología del color]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Contraste-De-Color|Contraste de color]]
- Fuente: temario de la UT1, «El color en la pantalla: el modelo RGB» y «Cómo se escribe un color en la web»; diapositivas, 14
