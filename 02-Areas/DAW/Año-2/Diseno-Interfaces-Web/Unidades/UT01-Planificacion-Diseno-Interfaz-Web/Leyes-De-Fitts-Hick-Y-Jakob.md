---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Fitts: más grande y más cerca, más fácil de pulsar; Hick: más opciones, más tarda en decidir; Jakob: el usuario espera que tu web funcione como las demás"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.4; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Ley de Fitts (DIW)"]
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

# Leyes de Fitts, Hick y Jakob

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

Tres leyes de la UX. **Fitts:** cuanto más grande y más cerca está un objetivo, más fácil es pulsarlo (botones importantes grandes y donde se esperan; en móvil, cerca del pulgar). **Hick:** cuantas más opciones, más se tarda en decidir (5 opciones claras mejor que 20; el menú horizontal se queda en 4–7 secciones). **Jakob:** el usuario pasa casi todo su tiempo en otras webs y espera que la tuya funcione igual (logo arriba a la izquierda, carrito arriba a la derecha, menú en la cabecera): innovar en lo básico confunde.

## Sintaxis

```css
.boton-principal { padding: 12px 24px; min-height: 44px; }   /* Fitts: objetivo grande */
nav ul { display: flex; gap: 24px; }                           /* Hick: 4-7 secciones */
```

## Ejemplo mínimo

Cuenta las opciones del menú principal de tu web y mide el área de los botones en la barra de dispositivos.

Cómo verificarlo: entre 4 y 7 opciones y botones de al menos 44 × 44 px en el móvil.

## Errores encontrados

- Menús de 15 entradas en la barra superior.
- El botón de acción principal pequeño y en una esquina.
- Logo que no lleva al inicio (rompe la ley de Jakob).

## Cuándo usarlo frente a alternativas

- Fitts para tamaño y posición de botones; Hick para menús y formularios; Jakob para decidir dónde va cada cosa.

## Preguntas de repaso
¿Qué dicen las leyes de Fitts y de Hick?;;Fitts: más grande y más cerca, más fácil de pulsar. Hick: más opciones, más se tarda en decidir.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Heuristicas-De-Nielsen|Heurísticas de Nielsen]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Affordance-Y-Retroalimentacion|Affordance y retroalimentación]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Tipos-De-Navegacion|Tipos de navegación]]
- Fuente: temario de la UT1, «Tres leyes de la experiencia de usuario»; diapositivas, 35
