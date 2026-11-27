---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Estructura base reutilizable (HTML y CSS, o Figma) con la parte común hecha y la zona variable marcada con comentarios; cada página nueva sale de ella; ojo con las licencias de las descargadas"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.10; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Plantillas (DIW)"]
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

# Plantillas web

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

Una **plantilla** es una estructura base reutilizable con la parte común hecha (cabecera, menú, pie) y una **zona variable** marcada con comentarios. Ventajas: coherencia, rapidez y mantenimiento (todas las páginas usan el mismo `estilos.css`). Tipos: propias, de frameworks, temas de CMS y de Figma (componente principal e instancias). Las descargadas tienen licencia (MIT, Creative Commons, solo uso personal): no todas permiten uso comercial.

*[imagen no publicada]*

## Sintaxis

```html
<!-- plantilla.html -->
<!-- ===== COMÚN: no cambiar ===== -->
<header>…</header>
<nav>…</nav>
<main>
    <!-- ===== VARIABLE: contenido de cada página ===== -->
</main>
<!-- ===== COMÚN ===== -->
<footer>…</footer>
```

## Ejemplo mínimo

Pasos: `plantilla.html` con `header`, `nav`, `main` y `footer`; CSS común; zona variable marcada; cada página nueva copia la plantilla y cambia el `title`.

Cómo verificarlo: construir y validar primero la plantilla; si está bien, todas las páginas que salen de ella también.

## Errores encontrados

- Cambiar el menú en una página y no en las demás: con solo HTML y CSS la cabecera se copia en cada página (incluirla una vez llega con JavaScript, PHP o frameworks).
- Usar una plantilla descargada sin mirar su licencia.

## Cuándo usarlo frente a alternativas

- Siempre que una web tenga más de una página.

Al diseñar una página nueva a partir de otra (duplicando el frame), la cabecera, el menú y el pie no se tocan: tienen que ser idénticos en todas las páginas.

## Preguntas de repaso
¿Qué marca una plantilla con comentarios y por qué?;;La parte común (no se toca) y la zona variable (el contenido de cada página), para que cada página nueva salga de ella sin romper lo común.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Guia-De-Estilo|Guía de estilo]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/CSS-Grid|CSS Grid]]
- Fuente: temario de la UT1, «1.10 Plantillas de diseño: creación y reutilización»; diapositivas, 42
