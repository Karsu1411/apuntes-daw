---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "slice(inicio, fin) copia una parte sin cambiar el original (fin excluido); splice(inicio, cantidad, ...nuevos) cambia el original: elimina, inserta y devuelve lo eliminado"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 02 «Arrays y colecciones», 2 «Extraer frente a eliminar» y ejemplos 9 y 10"
aliases: ["slice y splice (JavaScript)"]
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

# slice y splice

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Nombres parecidos, efectos opuestos. `slice` **copia** una parte y deja el original intacto. `splice` **modifica** el original: quita elementos desde una posición, puede insertar otros en su lugar y devuelve los quitados.

## Sintaxis

| | `slice(inicio, fin)` | `splice(inicio, cantidad, ...nuevos)` |
|---|---|---|
| Original | No cambia | Cambia |
| Segundo argumento | Posición **final, excluida** | **Cantidad** que se elimina |
| Devuelve | Array con la parte copiada | Array con los eliminados |
| Sin argumentos | `a.slice()`: copia entera | — |
| Insertar sin borrar | — | `a.splice(1, 0, "Y")` |

## Ejemplo mínimo

```js
const productos = ["A", "B", "C", "D"];
console.log(productos.slice(1, 3), productos);
const quitados = productos.splice(1, 2, "X");
console.log(quitados, productos);
productos.splice(1, 0, "Y");
console.log(productos);
```
Salida: `[ 'B', 'C' ] [ 'A', 'B', 'C', 'D' ]` (copia; original igual), `[ 'B', 'C' ] [ 'A', 'X', 'D' ]` (quita dos desde la 1 y pone X) y `[ 'A', 'Y', 'X', 'D' ]` (cantidad 0: solo inserta).

## Errores encontrados

- Leer el segundo argumento de `splice` como posición final, o el de `slice` como cantidad (Tema 2, «Extraer frente a eliminar»).
- Usar `splice` para "ver" una parte y destrozar el original; para mirar sin cambiar, `slice`.
- Guardar `const r = a.splice(...)` esperando el array resultante: `r` son los eliminados.

## Cuándo usarlo frente a alternativas

- `slice` para copiar o extraer sin tocar el original (copia de seguridad, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Referencia-Y-Copia-De-Arrays|copia independiente]]); `splice` para borrar o insertar en medio.
- En los extremos, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Push-Pop-Shift-Unshift|push, pop, shift y unshift]] se leen mejor.

## Preguntas de repaso
¿Qué significa el segundo argumento en `slice(1, 3)` y en `splice(1, 3)`?;;En `slice`, la posición final excluida (copia 1 y 2). En `splice`, la cantidad de elementos que se eliminan (3, desde la 1)
¿Cuál de los dos, `slice` o `splice`, modifica el array original y qué devuelve?;;`splice`: modifica el original y devuelve un array con los elementos eliminados. `slice` devuelve una copia y no cambia nada

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Push-Pop-Shift-Unshift|push, pop, shift y unshift]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Includes-E-IndexOf|includes e indexOf]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Referencia-Y-Copia-De-Arrays|Referencia y copia de arrays]]
- Fuente: Tema 2, «Extraer frente a eliminar», Tema 2, ejemplo 9, Tema 2, ejemplo 10
