---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "console.log(), console.warn() y console.error() muestran valores y por dónde pasa el programa; console.table() muestra arrays de objetos como tabla"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 7"
aliases: ["console.log (JavaScript)"]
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

# Métodos de console

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

El objeto `console` muestra información en la pestaña Console: `console.log()` (mensajes y valores), `console.warn()` (aviso, en amarillo), `console.error()` (error, en rojo) y `console.table()` (un array u objeto como tabla). Sirven para ver valores y **por dónde pasa** el programa.

## Sintaxis

```js
console.log("Valor de i:", i);
console.warn("Stock bajo");
console.error("El límite no es válido");
console.table([{ cafe: "Espresso", precio: 1.5 }]);
```

## Ejemplo mínimo

```js
const limite = Number("abc");
if (Number.isNaN(limite)) {
  console.error(`Entrada no válida: ${limite}`);
} else {
  console.log("Límite:", limite);
}
```
Salida (en rojo): `Entrada no válida: NaN`.

## Errores encontrados

- Dejar `console.log` de depuración en la entrega final.
- `console.log("Total: " + objeto)`: sale `[object Object]`; mejor `console.log("Total:", objeto)`.

## Cuándo usarlo frente a alternativas

- `console.log` para seguir valores rápido; para parar y mirar todo el estado, un [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Depuracion-Con-Breakpoints|breakpoint]].

## Preguntas de repaso
Tres métodos de `console` y para qué sirve cada uno;;`log` (mensajes y valores), `warn` (avisos, amarillo) y `error` (errores, rojo); además `table` para arrays de objetos.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Depuracion-Con-Breakpoints|Depuración con breakpoints]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Casos-De-Prueba|Casos de prueba]]
