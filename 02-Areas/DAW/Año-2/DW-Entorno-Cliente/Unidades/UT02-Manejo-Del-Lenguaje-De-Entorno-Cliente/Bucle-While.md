---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "while (condición) repite mientras se cumpla, comprobando antes (puede no ejecutarse nunca); algo dentro tiene que hacer que la condición llegue a ser falsa"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 6"
aliases: ["while (JavaScript)"]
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

# Bucle while

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`while` repite su bloque **mientras** la condición sea verdadera. Comprueba **antes** de cada vuelta, así que puede no ejecutarse ninguna vez. Algo dentro del cuerpo tiene que acercar la condición a falsa; si no, **bucle infinito**. Pregunta clave: ¿qué hace que algún día salga?

## Sintaxis

```js
let cuenta = 5;
while (cuenta >= 1) {
  console.log(cuenta);
  cuenta--;           // la actualización: sin ella, infinito
}
```

## Ejemplo mínimo

```js
let intentos = 3;
let acertado = false;
const respuestas = ["12", "15", "14"];
while (intentos > 0 && !acertado) {
  const r = Number(respuestas[3 - intentos]);
  acertado = r === 14;
  intentos--;
}
console.log(acertado ? "Acertado" : "Sin intentos", "· quedan", intentos);
```
Salida: `Acertado · quedan 0`.

## Errores encontrados

- **Olvidar `i++` o `intentos--`:** bucle infinito (la pestaña se cuelga).
- Condición que ya es falsa al empezar: el bucle no se ejecuta y parece que "no hace nada".

## Cuándo usarlo frente a alternativas

- `while` cuando no se sabe cuántas vueltas (hasta acertar, hasta que se acaben los intentos); si tiene que ejecutarse al menos una vez, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-Do-While|do...while]].

## Preguntas de repaso
¿Qué provoca un bucle infinito y cómo se evita?;;Una condición que nunca llega a ser falsa, normalmente porque falta la actualización (`i++`, `intentos--`).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-For|for]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-Do-While|do...while]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while (Python)]]
