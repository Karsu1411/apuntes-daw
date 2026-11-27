---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Lo declarado con let o const dentro de unas llaves solo existe dentro: fuera da ReferenceError; var no respeta el bloque; cada dato en el ámbito más pequeño posible"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 4"
aliases: ["Ámbito (JavaScript)"]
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

# Ámbito de bloque

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

El **ámbito** es la zona del código donde existe una variable. `let` y `const` tienen **ámbito de bloque**: lo declarado dentro de unas llaves (`if`, `for`, función) solo existe dentro; fuera da `ReferenceError`. `var` no respeta el bloque (solo la función), una de las razones para no usarla. Cada dato, en el ámbito más pequeño posible: demasiadas variables globales provocan cambios accidentales.

## Sintaxis

```js
if (true) {
  const mensaje = "Dentro";
  console.log(mensaje);   // funciona
}
// console.log(mensaje);  // ReferenceError: mensaje is not defined
```

## Ejemplo mínimo

```js
for (var i = 0; i < 3; i++) {}
console.log("var:", i);           // 3: se escapa del bloque
for (let j = 0; j < 3; j++) {}
console.log(typeof j);            // undefined: j no existe aquí
```

## Errores encontrados

- **Usar fuera de un bloque una variable declarada dentro con `let` o `const`** → `ReferenceError`.
- Declarar el acumulador dentro del bucle: se reinicia en cada vuelta.

## Cuándo usarlo frente a alternativas

- Declarar cada variable justo en el bloque donde se usa; lo que haga falta después del bucle, fuera de él.

## Preguntas de repaso
Ámbito de bloque;;;Las variables declaradas con `let` o `const` dentro de unas llaves solo existen dentro de ellas; fuera dan `ReferenceError`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Const-Let-Var|const, let y var]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Acumuladores-Y-Contadores|Acumuladores y contadores]]
