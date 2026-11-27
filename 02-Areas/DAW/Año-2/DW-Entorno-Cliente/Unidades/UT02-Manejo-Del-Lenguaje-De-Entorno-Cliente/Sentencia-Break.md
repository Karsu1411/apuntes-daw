---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "break termina el bucle (o el switch) en el que está, aunque la condición siga siendo verdadera"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 6"
aliases: ["break (JavaScript)"]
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

# break

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`break` **termina** el bucle en el que está, sin esperar a que la condición sea falsa; también cierra cada `case` de un `switch`.

## Sintaxis

```js
for (const x of lista) {
  if (x === buscado) {
    break;   // sale del for
  }
}
```

## Ejemplo mínimo

```js
const numeros = [4, 9, 15, 22, 30];
let primero;
for (const n of numeros) {
  if (n % 5 === 0) {
    primero = n;
    break;
  }
}
console.log("Primer múltiplo de 5:", primero);
```
Salida: `Primer múltiplo de 5: 15`.

## Errores encontrados

- Esperar que `break` salga de dos bucles anidados: solo sale del más interno.

## Cuándo usarlo frente a alternativas

- Buscar y parar en cuanto se encuentra; para saltarse solo una vuelta, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-Continue|continue]].

## Preguntas de repaso
Diferencia entre `break` y `continue`;;`break` termina el bucle; `continue` salta a la siguiente vuelta.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-Continue|continue]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Switch|switch]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break (Python)]]
