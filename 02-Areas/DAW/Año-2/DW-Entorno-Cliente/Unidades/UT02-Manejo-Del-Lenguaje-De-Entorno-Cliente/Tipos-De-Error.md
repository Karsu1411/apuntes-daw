---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Error de sintaxis: el código está mal escrito y no se ejecuta; error lógico: se ejecuta pero hace otra cosa; además, errores de ejecución como ReferenceError y TypeError"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 1"
aliases: ["Errores de sintaxis y lógicos (JavaScript)"]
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

# Tipos de error

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Un **error de sintaxis** es código mal escrito: no se ejecuta (`SyntaxError`). Un **error lógico** se ejecuta sin quejarse, pero el resultado no es el que se quería: es el más peligroso, porque no avisa. Entre medias están los errores **de ejecución**: el código es válido pero falla al correr (`ReferenceError` al usar algo que no existe, `TypeError` al usar un valor como lo que no es).

## Sintaxis

```js
// SyntaxError: falta el paréntesis
// console.log("hola";
console.log(noExiste);          // ReferenceError: noExiste is not defined
null.length;                    // TypeError: Cannot read properties of null
```

## Ejemplo mínimo

```js
const notas = [6, 8, 7];
let suma = 0;
for (let i = 1; i < notas.length; i++) {   // error lógico: empieza en 1
  suma += notas[i];
}
console.log(suma / notas.length);
```
Salida: `5`, sin ningún error; la media correcta es 7. Solo un caso de prueba lo descubre.

## Errores encontrados

- Pensar que "no da error" es "está bien": hay que [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Casos-De-Prueba|probar]].

## Cuándo usarlo frente a alternativas

- Sintaxis: lo marca el editor o Console al cargar. Ejecución: Console con la línea. Lógico: casos de prueba y breakpoints.

## Preguntas de repaso
Diferencia entre error de sintaxis y error lógico;;Sintaxis: el código está mal escrito y no se puede ejecutar. Lógico: se ejecuta, pero el resultado no es el que se quería.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Casos-De-Prueba|Casos de prueba]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Depuracion-Con-Breakpoints|Depuración con breakpoints]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|Tipos de error (Python)]]
