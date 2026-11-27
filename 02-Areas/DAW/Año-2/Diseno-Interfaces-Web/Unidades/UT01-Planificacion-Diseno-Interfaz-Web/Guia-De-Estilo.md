---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Documento vivo con las reglas visuales y de contenido (logotipo, color con contraste, tipografía, iconos, rejilla y espaciado en múltiplos de 8 px, componentes con sus estados, tono y voz, accesibilidad); con biblioteca de componentes es un sistema de diseño"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.9; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Guía de estilo (DIW)"]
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

# Guía de estilo

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

La **guía de estilo** es un documento vivo con las reglas visuales y de contenido para que la web sea coherente la haga quien la haga (símil: el reglamento de un deporte). Con biblioteca de componentes es un **sistema de diseño** (Material Design, Human Interface Guidelines, GOV.UK). Se lleva al código con [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Variables-CSS|variables CSS]].

*[imagen no publicada]*

## Sintaxis

Apartados:
- **Logotipo:** versiones (color, blanco, negro), tamaño mínimo, espacio de respeto y usos incorrectos.
- **Color:** códigos HEX/RGB, uso de cada uno y combinaciones permitidas con su contraste.
- **Tipografía:** tamaño de cada nivel (h1, h2, párrafo), pesos e interlineado.
- **Iconos e imágenes.**
- **Rejilla y espaciado:** múltiplos de 8 px.
- **Componentes** con todos sus estados (normal, hover, foco, deshabilitado).
- **Tono y voz:** tú o usted; "Reservar mesa" mejor que "Enviar".
- **Accesibilidad.**

## Ejemplo mínimo

```css
:root {
    --color-primario: #6F4E37;
    --color-fondo:    #FAF3E8;
    --color-acento:   #F28C28;
    --color-texto:    #16213E;
    --espacio: 8px;
}
.boton { background: var(--color-acento); color: var(--color-texto); padding: calc(var(--espacio) * 1.5) calc(var(--espacio) * 3); }
```
Cómo verificarlo: cambiar `--color-acento` en un sitio cambia todos los botones.

## Errores encontrados

- Guía que no coincide con el código.
- Componentes sin sus estados (el foco olvidado).

## Cuándo usarlo frente a alternativas

- Antes de maquetar, y se mantiene viva ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Guia-De-Estilo-Viva|UT02]]).

En Figma la guía es un frame propio (1440 × 2000) en una página aparte, con separaciones en múltiplos de 8, que se exporta a PDF entero desde *Export*. Si algo sale cortado, se aumenta el alto del frame.

## Preguntas de repaso
Diferencia entre guía de estilo y plantilla;;La guía son las reglas (color, tipografía, componentes); la plantilla es el archivo base reutilizable construido con ellas.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Plantillas-Web|Plantillas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Regla-60-30-10|Regla 60-30-10]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Tipografia-Web|Tipografía web]]
- Fuente: temario de la UT1, «1.9 La guía de estilo»; diapositivas, 35
- Guía Figma de la práctica: «Paso 1 · Preparar el archivo» y «Paso 9 · Compartir el enlace y exportar el PDF» y «Del diseño al CSS: cómo se usa lo que habéis hecho en la Parte B»
