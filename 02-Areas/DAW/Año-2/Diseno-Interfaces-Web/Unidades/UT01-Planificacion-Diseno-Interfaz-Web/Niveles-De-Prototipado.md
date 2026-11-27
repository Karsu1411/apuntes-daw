---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Boceto (papel), wireframe (estructura en grises, baja fidelidad), mockup (aspecto final estático, alta fidelidad) y prototipo (mockup navegable); en grises para discutir la estructura"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.7; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Wireframe y mockup (DIW)"]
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

# Boceto, wireframe, mockup y prototipo

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

Antes del código se pasa por niveles de fidelidad creciente. El **wireframe** va en **grises** para discutir la **estructura** sin distraerse con colores. Convenciones: rectángulo con X = imagen, líneas grises = texto (el título, más gruesa), etiquetas para lo que no se entienda y versión móvil y escritorio (*mobile first*: en pantalla pequeña no cabe todo y obliga a priorizar).

*[imagen no publicada]*

## Sintaxis

| Nivel | Qué muestra | Herramienta |
|---|---|---|
| Boceto | Distribución aproximada | Papel |
| Wireframe | Estructura en grises, baja fidelidad | Figma, Balsamiq |
| Mockup | Aspecto final, estático, alta fidelidad | Figma |
| Prototipo | Mockup navegable | Figma (Prototype) |

## Ejemplo mínimo

Del mapa de navegación a un wireframe móvil de la portada: cabecera, héroe con rectángulo con X y un botón, tres tarjetas en columna y pie.

Cómo verificarlo: alguien que no conoce la web entiende qué hay en cada bloque sin colores ni textos reales.

## Errores encontrados

- Confundir mockup (estático, alta fidelidad) con prototipo (interactivo).
- Wireframe con colores y fotos: se acaba discutiendo el color y no la estructura.

## Cuándo usarlo frente a alternativas

- Wireframe para validar estructura; mockup para validar aspecto; prototipo para probar con usuarios.

Prototipo de alta fidelidad en Figma: un frame por pantalla (escritorio 1440 × 1024, móvil 390 × 844), enlaces en la pestaña *Prototype* (On click → Navigate to → pantalla destino), un *flow starting point* por cada versión y el enlace compartido como *Anyone with the link · can view*, comprobado en una ventana de incógnito.

## Preguntas de repaso
Diferencia entre wireframe, mockup y prototipo;;Wireframe: estructura en grises (baja fidelidad). Mockup: aspecto final estático (alta fidelidad). Prototipo: mockup navegable.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Arquitectura-De-La-Informacion|Arquitectura de la información]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Herramientas-De-Diseno|Herramientas de diseño]]
- Fuente: temario de la UT1, «De la idea a la web: niveles de fidelidad»; diapositivas, 14
- Guía Figma de la práctica: «Paso 7 · Diseñar las 3 pantallas» y «Paso 8 · Crear el prototipo»
