---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Probar es comprobar si el resultado es el esperado; depurar, investigar por qué no: reproducir, observar, formular una hipótesis, comprobar y corregir; si el recurso no llega es Network (404), si falla al ejecutarse es Console"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["Depurar con DevTools (JavaScript)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/javascript, flashcards/dwec]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Probar y depurar

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

**Probar** es comprobar si el resultado coincide con el esperado; **depurar**, investigar **por qué** no coincide. Flujo: reproducir → observar errores y estado → formular una hipótesis → comprobar con las herramientas → corregir y volver a probar. Un **404** en Network significa que el servidor no encuentra ese recurso en esa dirección: si `app.js` da 404, sus eventos nunca se registran y el fallo se ve en **Network**, no en Console. Un **breakpoint** detiene la ejecución en una línea para ver las variables y avanzar paso a paso.

## Sintaxis

| Síntoma | Dónde se ve | Ejemplo |
|---|---|---|
| El recurso no llega | Network | `app.js` con estado 404 |
| Llega pero falla al ejecutarse | Console | `TypeError` en la línea del selector |
| El DOM no es el esperado | Elements | Falta la clase `oscuro` |
| Un valor no es el esperado | Sources (breakpoint) | `clics` vale 0 donde esperabas 1 |

## Ejemplo mínimo

Renombra `app.js` a `principal.js` sin cambiar el HTML.

Cómo verificarlo: Network muestra `app.js` con **404** (tipo `script`); el botón no hace nada porque el script no se ejecutó. Al explicarlo: el recurso concreto, el estado y la consecuencia.

## Errores encontrados

- **Decir solo "hay un error" ante un 404**, sin nombrar el recurso que falta ni su consecuencia (examen UD1).
- Cambiar código al azar sin una hipótesis.
- Estrategia de la guía para el examen: en cada respuesta, nombrar el elemento concreto, explicar qué ocurre y justificar por qué.

## Cuándo usarlo frente a alternativas

- Siempre que algo no funcione: primero Network, después Console, después Elements y, si hace falta, un breakpoint.

## Preguntas de repaso
¿Qué herramienta de DevTools usas para un `app.js` que no carga y cuál para un error al ejecutarlo?;;Network para el que no carga (estado 404); Console para el error de ejecución (mensaje y línea).
Diferencia entre probar y depurar;;Probar es comprobar si el resultado coincide con el esperado; depurar es investigar por qué no coincide.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DevTools|DevTools]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Integrar-Scripts|Integrar scripts]]
