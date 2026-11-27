---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Diez reglas prácticas para revisar si una interfaz es usable, de la visibilidad del estado del sistema a la ayuda y documentación"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.4; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Heurísticas de Nielsen"]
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

# Heurísticas de Nielsen

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

Una **heurística** es una regla práctica basada en la experiencia: no es una ley exacta, sino un atajo que suele funcionar (del griego *heurískein*, "encontrar", la raíz de *¡eureka!*). Jakob Nielsen propuso diez para **revisar si una interfaz es usable**.

## Sintaxis

| # | Heurística | Ejemplo |
|---|---|---|
| 1 | Visibilidad del estado del sistema | Barra de progreso; "Enviando…" al pulsar |
| 2 | Relación con el mundo real | "Carrito", no "Array de productos" |
| 3 | Control y libertad del usuario | Deshacer, cancelar, volver atrás |
| 4 | Consistencia y estándares | El logo lleva al inicio; enlaces siempre del mismo color |
| 5 | Prevención de errores | Confirmar antes de borrar algo importante |
| 6 | Reconocer mejor que recordar | Opciones en un menú en vez de memorizarlas |
| 7 | Flexibilidad y eficiencia | Atajos de teclado para expertos |
| 8 | Diseño estético y minimalista | Solo la información necesaria |
| 9 | Ayudar a reconocer y corregir errores | "La contraseña debe tener al menos 8 caracteres", no "Error 403" |
| 10 | Ayuda y documentación | Preguntas frecuentes, pistas junto a un campo difícil |

## Ejemplo mínimo

Revisa el formulario de reserva de una web real con la tabla: anota cada heurística que incumple.

Cómo verificarlo: cada problema encontrado tiene un número de heurística y una propuesta de arreglo.

## Errores encontrados

- Confundir la 1 (el sistema dice qué está pasando) con la 9 (los mensajes de error se entienden).
- Mensajes de error técnicos ("Error 500").

## Cuándo usarlo frente a alternativas

- Para evaluar un diseño sin usuarios a mano; no sustituye a probarlo con usuarios reales.

## Preguntas de repaso
"Enviando…" al pulsar un botón: ¿qué heurística de Nielsen cumple?;;La 1, visibilidad del estado del sistema.
"La contraseña debe tener al menos 8 caracteres" en vez de "Error 403": ¿qué heurística es?;;La 9, ayudar a reconocer, diagnosticar y corregir errores.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/IPO-UI-Y-UX|IPO, UI y UX]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Leyes-De-Fitts-Hick-Y-Jakob|Leyes de Fitts, Hick y Jakob]]
- Fuente: temario de la UT1, «Las 10 heurísticas de Nielsen»; diapositivas, 35
