---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "new Date() crea la fecha y hora actuales; getFullYear(), getMonth() (de 0 a 11: enero es 0), getDate() y toLocaleString() para leerla y mostrarla"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 2.4"
aliases: ["Date (JavaScript)"]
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

# Date

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

`Date` representa una fecha y hora; `new Date()` crea la actual. Se lee con `getFullYear()`, `getMonth()`, `getDate()` (día del mes), `getDay()` (día de la semana, 0 = domingo), `getHours()`... y se muestra con `toLocaleString()` o `toLocaleDateString()`. **Peculiaridad:** `getMonth()` devuelve de **0 a 11** (enero es 0): un buen ejemplo de por qué hay que leer la documentación.

## Sintaxis

```js
const ahora = new Date();
ahora.getFullYear()           // 2026
ahora.getMonth()              // 10 en noviembre
ahora.getDate()               // día del mes
ahora.toLocaleString("es-ES") // "21/11/2026, 18:30:00"
const examen = new Date(2026, 10, 27);   // 27 de noviembre: mes 10
```

## Ejemplo mínimo

```js
const fecha = new Date(2026, 10, 27);
console.log(fecha.getMonth(), fecha.getMonth() + 1, fecha.toLocaleDateString("es-ES"));
```
Salida: `10 11 27/11/2026`.

## Errores encontrados

- Mostrar `getMonth()` tal cual como número de mes: sale uno menos. Se suma 1.
- `new Date(2026, 11, 27)` creyendo que es noviembre: es diciembre.
- Olvidar los paréntesis: `ahora.getFullYear` es la función, no el año; hay que llamarla, `ahora.getFullYear()`. Y no hace falta otro `new Date()` si la variable ya existe. (laboratorio, 3)

## Cuándo usarlo frente a alternativas

- `toLocaleString` para mostrar al usuario; los `get...` para calcular.

## Preguntas de repaso
¿Qué devuelve `getMonth()` en enero y por qué hay que tenerlo en cuenta?;;0: los meses van de 0 a 11, así que para mostrarlo se suma 1.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Math|Math]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Generar-Contenido|Generar contenido]]
- Fuente: apuntes de la UD3, «2.4 Date · fecha y hora»
- Laboratorio del aula: experimento 3
