---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "function f(a, b = 1): b vale 1 solo si se omite el argumento o se pasa undefined; 0, null o \"\" no activan el valor por defecto"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «Diferentes maneras de escribir funciones» y ejemplo 7"
aliases: ["Parámetros por defecto (JavaScript)"]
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

# Parámetros por defecto

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Un **parámetro por defecto** trae un valor de reserva para cuando la llamada no lo da. Se activa **solo** si el argumento se omite o vale `undefined`.

## Sintaxis

```js
function nombre(param1, param2 = valorPorDefecto) {
  // ...
}
```

## Ejemplo mínimo

```js
function coste(precio, cantidad = 1) {
  return precio * cantidad;
}
console.log(coste(9));
console.log(coste(9, 3));
console.log(coste(9, 0));
console.log(coste(9, undefined));
console.log(coste(9, null));
```
Salida: `9`, `27`, `0`, `9` y `0`. El 0 es un valor válido y no activa el defecto; `undefined` sí. `null` tampoco lo activa: cuenta como 0 en la multiplicación.

## Errores encontrados

- Suponer que 0 activa el valor por defecto (errores frecuentes del Tema 1): solo `undefined` u omitir el argumento.
- Sustituirlo por `cantidad = cantidad || 1`: trata 0 como si faltara (es *falsy*, ver [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Truthy-Y-Falsy|Truthy y falsy]]) y devuelve el precio de una unidad.
- Poner un parámetro con valor por defecto antes que uno sin él: para usar el defecto habría que pasar `undefined` a mano. Los que tienen defecto, al final.

## Cuándo usarlo frente a alternativas

- Para datos opcionales con un valor habitual (cantidad 1, IVA 21). Si el dato es obligatorio, mejor [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Validar-Entradas|validarlo]] que inventarle un valor.

## Preguntas de repaso
¿Qué valores activan un parámetro por defecto?;;Solo omitir el argumento o pasar `undefined`; `0`, `""` o `null` no lo activan

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Parametros-Y-Argumentos|Parámetros y argumentos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Truthy-Y-Falsy|Truthy y falsy]]
- Fuente: Tema 1, «Diferentes maneras de escribir funciones», Tema 1, ejemplo 7
