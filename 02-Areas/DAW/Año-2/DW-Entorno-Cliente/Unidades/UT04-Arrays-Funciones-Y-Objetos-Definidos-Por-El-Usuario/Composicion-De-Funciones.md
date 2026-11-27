---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "Programación modular: funciones pequeñas de una sola tarea que se llaman entre sí; mejor puras (mismo resultado con los mismos argumentos y sin tocar nada de fuera)"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», ejemplo 12, reto 12 y «Validación y funciones puras»"
aliases: ["Componer funciones (JavaScript)"]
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

# Componer funciones

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

**Componer** es construir una función grande llamando a otras pequeñas, cada una con una sola tarea. Es la **programación modular** aplicada: cada fórmula se escribe una vez. Ayuda que sean **funciones puras**: con los mismos argumentos devuelven siempre lo mismo y no modifican nada de fuera.

## Sintaxis

```js
function subtotal(precio, cantidad) { return precio * cantidad; }
function descuento(total, porcentaje) { return total * porcentaje / 100; }
function totalFinal(precio, cantidad, porcentaje) {
  const base = subtotal(precio, cantidad);       // usa una
  return base - descuento(base, porcentaje);     // y otra
}
```

## Ejemplo mínimo

```js
function subtotal(precio, cantidad) {
  return precio * cantidad;
}
function descuento(total, porcentaje) {
  return total * porcentaje / 100;
}
function totalFinal(precio, cantidad, porcentaje) {
  const base = subtotal(precio, cantidad);
  return base - descuento(base, porcentaje);
}
console.log(totalFinal(150, 3, 20));
```
Salida: `360`: tres monitores de 150 € son 450, y el 20 % de descuento, 90. Si cambia la fórmula del descuento, se corrige solo en `descuento`.

## Errores encontrados

- Repetir la fórmula dentro de la función grande en vez de llamar a la pequeña: el reto pide expresamente no repetir fórmulas (Tema 1, reto 12).
- Funciones que modifican variables de fuera: el resultado depende del orden de las llamadas y cuesta probarlas por separado.

## Cuándo usarlo frente a alternativas

- En cuanto una función hace dos cosas (calcular y presentar, calcular dos importes): se parte en dos y una llama a la otra.
- Función pura siempre que se pueda; las que muestran en pantalla o guardan datos son impuras por naturaleza, y conviene que sean pocas y estén separadas del cálculo.

## Preguntas de repaso
¿Qué es una función pura?;;La que, con los mismos argumentos, devuelve siempre el mismo resultado y no modifica nada de fuera (variables globales, arrays recibidos, la página)

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Declarar-Y-Llamar-Funciones|Declarar y llamar funciones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Return|return]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Callbacks|Callbacks]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Referencia-Y-Copia-De-Arrays|Referencia y copia de arrays]]
- Fuente: Tema 1, ejemplo 12, Tema 1, «Validación y funciones puras», Tema 1, avance de TechStock
