---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "La aplicación se carga y espera (clic, tecla, envío, temporizador, respuesta de red); cuando ocurre el evento, se ejecuta la función asociada con addEventListener"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["Eventos (introducción, JavaScript)"]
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

# Programación dirigida por eventos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

En el navegador, el código no se ejecuta de principio a fin y ya: la aplicación **se carga y espera**. Cuando ocurre un **evento** (un clic, una tecla, el envío de un formulario, un temporizador, la respuesta de la red), se ejecuta la **función asociada** a ese evento. Se asocia con `addEventListener` (se estudia a fondo en la UD5).

## Sintaxis

```js
elemento.addEventListener("click", () => {
  // se ejecuta cada vez que hay un clic
});
setTimeout(() => console.log("han pasado 2 s"), 2000);   // evento de tiempo
```

## Ejemplo mínimo

```js
let clics = 0;
document.querySelector("#tema").addEventListener("click", () => {
  clics++;
  document.querySelector("#estado").textContent = `Clics: ${clics}`;
});
```
Cómo verificarlo: con un breakpoint en `clics++`, la ejecución solo se detiene al hacer clic: el código del evento no corre hasta que ocurre el evento.

## Errores encontrados

- Esperar que el código de dentro de la función se ejecute al cargar la página: solo corre cuando llega el evento.
- Escribir `addEventListener("click", miFuncion())` con paréntesis: se ejecuta al momento y se registra su resultado.

## Cuándo usarlo frente a alternativas

- Toda interacción del usuario se programa así; el código de carga, solo para preparar la página.

## Preguntas de repaso
Programación dirigida por eventos;;;La aplicación se carga y espera acciones (clic, tecla, envío, respuesta de red); cuando ocurre una, ejecuta la función asociada.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Integrar-Scripts|Integrar scripts]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Probar-Y-Depurar|Probar y depurar]]
