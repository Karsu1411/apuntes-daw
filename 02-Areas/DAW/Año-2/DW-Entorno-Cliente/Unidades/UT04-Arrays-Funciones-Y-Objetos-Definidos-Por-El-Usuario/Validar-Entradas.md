---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "Comprobar los argumentos al principio y salir con return null (retorno temprano) si no valen, antes de calcular; con Number.isFinite y Number.isInteger"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «Validación y funciones puras» y ejemplo 8"
aliases: ["Validar entradas (JavaScript)"]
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

# Validar entradas en una función

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

**Validar** es comprobar los argumentos antes de usarlos para no calcular con datos imposibles (precio negativo, cantidad decimal, texto). Si no valen, la función sale al momento con un valor de señal, como `null` (**retorno temprano**), y quien llama decide qué hacer.

## Sintaxis

```js
function nombre(dato) {
  if (/* dato no válido */) {
    return null;            // señal de dato rechazado
  }
  // aquí el dato ya es válido
  return resultado;
}
```

## Ejemplo mínimo

```js
function totalSeguro(precio, cantidad) {
  if (!Number.isFinite(precio) || precio < 0 ||
      !Number.isInteger(cantidad) || cantidad < 0) {
    return null;
  }
  return precio * cantidad;
}
console.log(totalSeguro(25, 3));
console.log(totalSeguro(-2, 3));
console.log(totalSeguro(25, 2.5));
console.log(totalSeguro("25", 3));
```
Salida: `75` y tres veces `null`: precio negativo, cantidad decimal y precio en texto (`Number.isFinite("25")` es `false`).

## Errores encontrados

- Validar con `typeof x === "number"`: deja pasar `NaN` e `Infinity`, que también son de tipo number.
- Olvidar comprobar el `null` al usar el resultado: `totalSeguro(-2, 3) + 5` da `5`, porque `null` cuenta como 0.
- Juntar las condiciones con `&&` en vez de `||`: el dato solo se rechazaría si fallara todo a la vez.

## Cuándo usarlo frente a alternativas

- En las funciones que reciben datos de fuera (usuario, formulario en la UD5). Entre funciones propias que ya se pasan datos buenos, no hace falta repetirla.
- Devolver `null` frente a lanzar un error: `null` es lo que usa el material; los errores propios (`throw`) no están en estos temas.

## Preguntas de repaso
¿Por qué validar con `Number.isFinite` y no con `typeof x === "number"`?;;Porque `typeof NaN` e `typeof Infinity` son `"number"`; `Number.isFinite` los rechaza

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Funciones-Predefinidas|Funciones predefinidas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Return|return]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operadores-Logicos|Operadores lógicos]]
- Fuente: Tema 1, «Validación y funciones puras», Tema 1, ejemplo 8, Tema 1, ejercicio 9
