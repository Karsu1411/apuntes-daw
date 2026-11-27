---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "console.dir() inspecciona un objeto con sus propiedades; un método mal escrito (toUppercase) da TypeError ... is not a function porque JavaScript distingue mayúsculas"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 7"
aliases: ["console.dir (JavaScript)"]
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

# Depurar objetos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

Un objeto no se aprende solo cuando funciona: hay que saber localizar qué propiedad o método provoca un error. `console.dir(objeto)` muestra el objeto con todas sus propiedades para explorarlo. El error típico es escribir mal un método: JavaScript **distingue mayúsculas y minúsculas**, y `toUppercase()` da `TypeError: ... is not a function`. Rutina: reproducir → leer el error → localizar la línea → inspeccionar → corregir → volver a probar.

## Sintaxis

```js
console.dir(document);      // explorar un objeto
console.dir(location);
```

## Ejemplo mínimo

```js
const texto = "Hola";
try {
  console.log(texto.toUppercase());
} catch (e) {
  console.log(e.name + ": " + e.message);
}
console.log(texto.toUpperCase());
```
Salida: `TypeError: texto.toUppercase is not a function` y `HOLA`.

## Errores encontrados

- Leer solo "TypeError" y no el resto del mensaje: dice qué nombre no es una función.
- Inventar el nombre de un método en lugar de consultarlo (MDN o `console.dir`).
- Arreglar errores en desorden: primero el `ReferenceError` (variable mal escrita, `valro`); al corregirlo aparece el siguiente, el `TypeError` de un `querySelector` que devuelve `null`. Y un breakpoint no es un `console.log`: detiene el código para inspeccionar. (laboratorio, 10)

## Cuándo usarlo frente a alternativas

- `console.dir` para explorar qué tiene un objeto; un breakpoint para ver valores durante la ejecución ([[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Depuracion-Con-Breakpoints|UT02]]).

## Preguntas de repaso
¿Qué error da `texto.toUppercase()` y por qué?;;`TypeError: texto.toUppercase is not a function`: el método es `toUpperCase` y JavaScript distingue mayúsculas.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objetos-Propiedades-Y-Metodos|Objetos, propiedades y métodos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Metodos-De-Console|Métodos de console (UT02)]]
- Fuente: apuntes de la UD3, «Depurar y documentar el código»
- Ejemplo del aula: Centro de control de una misión web, «Depuración»
- Laboratorio del aula: experimento 10
