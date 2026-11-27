---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Qué páginas hay y cómo se conectan: inventario, agrupar, nombrar y dibujar el mapa (niveles 0, 1 y 2); estructuras jerárquica, lineal, en red o mixta; y el flujo de usuario de cada tarea"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.7; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Mapa de navegación (DIW)"]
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

# Arquitectura de la información y mapa de navegación

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

La **arquitectura de la información** decide qué páginas hay y cómo se conectan; se dibuja en el **mapa de navegación** (*sitemap*), antes que las pantallas. Cuatro pasos: inventario del contenido, agruparlo en secciones con sentido para el usuario, nombres claros con sus palabras y dibujar el mapa (nivel 0 la portada, nivel 1 las secciones del menú, nivel 2 las subsecciones). Estructuras: **jerárquica** (árbol, la mayoría), **lineal** (proceso de compra), **en red** (Wikipedia) y **mixta**. El **flujo de usuario** es el camino para hacer una tarea.

*[imagen no publicada]*

## Sintaxis

```mermaid
flowchart TD
    I[Inicio] --> C[Carta]
    I --> R[Reservas]
    I --> N[Nosotros]
    C --> C1[Cafés]
    C --> C2[Dulces]
```

## Ejemplo mínimo

Flujo de la reserva del temario: portada (ve "Reservar") → reservas (día y hora) → formulario (nombre, teléfono, personas) → confirmación.

Cómo verificarlo: el usuario sabe en todo momento dónde está y no hay pasos innecesarios (la "regla de los tres clics" no es estricta).

## Errores encontrados

- Agrupar según la organización interna y no según el usuario (símil del supermercado: la leche junto a la lejía).
- Nombres de sección que solo entiende quien hizo la web.

## Cuándo usarlo frente a alternativas

- Antes de los wireframes; el mapa decide el menú y las plantillas.

## Preguntas de repaso
Cuatro estructuras de navegación y un ejemplo de cada una;;Jerárquica (árbol, la mayoría), lineal (proceso de compra), en red (Wikipedia) y mixta (tienda con compra lineal).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Niveles-De-Prototipado|Niveles de prototipado]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Tipos-De-Navegacion|Tipos de navegación]]
- Fuente: temario de la UT1, «Arquitectura de la información» y «El mapa de navegación»; diapositivas, 10
