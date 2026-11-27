---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Código a mano, CMS, constructor visual o framework JS; Figma (en clase), Penpot, Balsamiq o papel para diseñar; validadores del W3C, Can I use y DevTools para comprobar"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.6; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Figma y herramientas (DIW)"]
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

# Herramientas de diseño y formas de hacer una web

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

Cuatro formas de hacer una web: **código a mano** (máximo control, lo del módulo), **CMS** como WordPress (tema y contenido sin programar), **constructor visual** como Wix o Squarespace (rápido, menos control) y **frameworks JS** como React, Vue o Angular (aplicaciones complejas). Para diseñar: **Figma** (en el navegador, colaborativa, plan educativo; la de clase), Penpot (libre), Balsamiq (baja fidelidad), Sketch (macOS), Adobe XD (sin desarrollo activo) y papel.

## Sintaxis

Figma en seis pasos:
1. Nuevo archivo.
2. `F` para un frame (Desktop o móvil).
3. `R` rectángulo y `T` texto.
4. `Ctrl + Alt + K` crea un componente.
5. `Shift + A` añade Auto layout (lo que hará Flexbox).
6. Pestaña **Prototype** para enlazar frames y reproducir.

## Ejemplo mínimo

En Figma, un frame móvil con una tarjeta hecha componente y Auto layout vertical; duplícala tres veces como instancias.

Cómo verificarlo: al cambiar el componente principal, cambian las tres instancias.

## Errores encontrados

- Saltarse el diseño y maquetar directamente: cambiar código cuesta horas, cambiar un dibujo minutos.

- Crear el archivo en *Drafts*: en el plan gratuito, quien entra por invitación solo puede ver. Se crea dentro de un equipo gratuito y se comparte con *Can edit* (Guía Figma, apartado 2).
- Usar una copia suelta del botón en lugar de arrastrar una instancia desde *Assets*: al cambiar el componente, esa copia no cambia.
- Dibujar fuera del frame: no sale ni en el PDF ni en el prototipo.

## Cuándo usarlo frente a alternativas

- Papel o Balsamiq para bocetos rápidos; Figma o Penpot para mockups y prototipos.

En Figma, cuatro piezas que luego tienen equivalente en CSS: **estilo** (color o texto con nombre, como una variable), **componente** (se crea una vez y se reutiliza), **variante** (cada versión de un componente, por ejemplo los estados de un botón) y **Auto layout** (ordena en fila o columna, como Flexbox). Plan gratuito: 3 archivos de diseño en equipo y 3 páginas por archivo. Si no encuentras un menú, Ctrl + / busca la acción por su nombre.

## Preguntas de repaso
¿Qué hace Auto layout en Figma y a qué equivale en CSS?;;Coloca los elementos de un frame en fila o columna con separación automática; equivale a Flexbox.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Niveles-De-Prototipado|Niveles de prototipado]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Flexbox|Flexbox]]
- Fuente: temario de la UT1, «1.6 Tecnologías y herramientas para el diseño web» y «Primeros pasos con Figma»; diapositivas, 4
- Guía Figma de la práctica: «3. Conocer la interfaz de Figma» y «Problemas frecuentes»
