---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "for (let i = 0; i < a.length; i++) cuando hace falta el índice; for (const x of a) para cada valor; con un acumulador se suma o cuenta, y una función puede recibir el array y devolver el resultado"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 02 «Arrays y colecciones», 2 «Recorrer una colección», «Conectar funciones y arrays», ejecución guiada y ejemplos 6, 7 y 12"
aliases: ["Recorrer arrays (JavaScript)"]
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

# Recorrer arrays

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

**Recorrer** es pasar por todos los elementos para hacer algo con cada uno. El `for` con contador da el índice; el `for...of` da directamente cada valor. Con un **acumulador** se suma o se cuenta mientras se recorre, y una función que recibe el array puede devolver ese resultado.

## Sintaxis

```js
for (let i = 0; i < precios.length; i++) {   // índice: i < length
  console.log(i, precios[i]);
}
for (const precio of precios) {               // cada valor
  console.log(precio);
}
```

## Ejemplo mínimo

```js
const precios = [25, 15, 150];
for (let i = 0; i < precios.length; i++) {
  console.log("Índice", i, "precio", precios[i]);
}
function sumar(valores) {
  let total = 0;
  for (const v of valores) {
    total += v;
  }
  return total;
}
console.log(sumar(precios), sumar([]));
```
Salida: Las tres líneas de índice y precio, y `190 0`: con un array vacío el bucle no da ninguna vuelta y queda el valor inicial del acumulador.

## Errores encontrados

- `i <= length`: da una vuelta de más con `precios[3]`, que es `undefined`; en una suma, el total pasa a `NaN` (Tema 2, ejemplo 6).
- Empezar en `i = 1`: se salta el primer elemento.
- Declarar el acumulador dentro del bucle: se reinicia en cada vuelta.

## Cuándo usarlo frente a alternativas

- `for...of` cuando solo importan los valores; `for` con índice cuando hace falta la posición o recorrer varios arrays a la vez (arrays paralelos del avance de TechStock).
- En el Tema 3 se pasará de estos bucles a `forEach`, `map`, `filter` y `reduce`.

## Preguntas de repaso
¿Cuándo usar `for` clásico en vez de `for...of` para recorrer un array?;;Cuando hace falta la posición (índice), recorrer solo una parte o varios arrays a la vez; `for...of` entrega directamente cada valor

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-For|Bucle for]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Acumuladores-Y-Contadores|Acumuladores y contadores]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Arrays|Arrays]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Return|return]]
- Fuente: Tema 2, «Recorrer una colección», Tema 2, «Conectar funciones y arrays», Tema 2, ejecución guiada, Tema 2, ejemplo 7, Tema 2, ejemplo 12
