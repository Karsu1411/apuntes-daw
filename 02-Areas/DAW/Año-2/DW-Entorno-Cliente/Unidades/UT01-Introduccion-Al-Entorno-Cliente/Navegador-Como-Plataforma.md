---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Motor de renderizado (HTML y CSS a DOM y a pantalla), motor de JavaScript y APIs del navegador (DOM, eventos, almacenamiento, red), dentro de una sandbox; JavaScript se estandariza como ECMAScript"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["Navegador (JavaScript)"]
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

# El navegador como plataforma

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

El navegador es una **plataforma de ejecución** con piezas distintas: el **motor de renderizado** analiza el HTML, construye el [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DOM|DOM]], calcula los estilos y pinta; el **motor de JavaScript** ejecuta el código; y las **APIs del navegador** (DOM, eventos, almacenamiento local, `fetch`) son servicios del navegador, no del lenguaje: JavaScript por sí solo no conoce la página, la red ni el teclado. Todo corre en una **sandbox**: aislamiento entre sitios y pestañas, permisos del usuario y políticas de origen (una web no puede leer cualquier archivo del disco). JavaScript nació en 1995 en Netscape y se estandariza como **ECMAScript** (ECMA-262, 1997); el soporte puede variar entre navegadores.

## Sintaxis

```js
// Lenguaje (ECMAScript): existe también en Node
const total = [1, 2, 3].reduce((a, b) => a + b, 0);
// APIs del navegador: solo existen en el navegador
document.querySelector("h1");     // DOM
localStorage.setItem("tema", "oscuro");   // almacenamiento
```

## Ejemplo mínimo

Ejecuta `typeof document` en la consola del navegador y en `node`.

Cómo verificarlo: en el navegador da `"object"`; en Node, `"undefined"`: el DOM es del navegador, no de JavaScript.

## Errores encontrados

- Creer que `document` o `fetch` son parte del lenguaje: son APIs del entorno.
- Usar una característica nueva sin comprobar el soporte (caniuse) en los navegadores objetivo.

## Cuándo usarlo frente a alternativas

- Probar siempre en los navegadores que va a usar la gente (Chrome, Firefox, Safari en móvil).

## Preguntas de repaso
¿Qué tres piezas principales tiene un navegador para ejecutar una web?;;Motor de renderizado (HTML y CSS → DOM → pantalla), motor de JavaScript y APIs del navegador (DOM, eventos, almacenamiento, red).
ECMAScript;;;Especificación estándar (ECMA-262) que define el lenguaje que conocemos como JavaScript.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DOM|DOM]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Cliente-Y-Servidor|Cliente y servidor]]
