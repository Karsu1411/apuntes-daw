---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Un breakpoint en Sources detiene la ejecución en una línea para ver las variables y avanzar con Step over; flujo: reproducir, leer el error, localizar la línea, inspeccionar, hipótesis, corregir y volver a probar"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 7"
aliases: ["Breakpoints (JavaScript)"]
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

# Depuración con breakpoints

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Un **breakpoint** (punto de ruptura) en DevTools → **Sources** detiene la ejecución en una línea; desde ahí se ven las variables (panel *Scope*) y se avanza línea a línea con **Step over**. Flujo de depuración: reproducir → leer el error → localizar la línea → inspeccionar valores → hipótesis → corregir → volver a probar.

## Sintaxis

```js
for (let i = 0; i < notas.length; i++) {
  debugger;            // breakpoint desde el código (con DevTools abiertas)
  suma += notas[i];
}
```

## Ejemplo mínimo

El error lógico de [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Error|tipos de error]] (el `for` que empieza en 1): breakpoint en `suma += notas[i]` y mira `i` en cada parada.

Cómo verificarlo: la primera parada ya tiene `i = 1`: la nota de la posición 0 nunca se suma.

## Errores encontrados

- Poner el breakpoint en una línea que no se ejecuta (dentro de un `if` que no se cumple) y creer que el depurador falla.
- Dejar `debugger;` en el código entregado.

## Cuándo usarlo frente a alternativas

- Cuando un valor no es el esperado y no está claro dónde cambia; para un vistazo rápido, `console.log`.

## Preguntas de repaso
¿Para qué sirve un breakpoint y qué hace Step over?;;Detiene la ejecución en una línea para ver las variables; Step over ejecuta la línea actual y para en la siguiente.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Metodos-De-Console|Métodos de console]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Casos-De-Prueba|Casos de prueba]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Probar-Y-Depurar|Probar y depurar (UT01)]]
