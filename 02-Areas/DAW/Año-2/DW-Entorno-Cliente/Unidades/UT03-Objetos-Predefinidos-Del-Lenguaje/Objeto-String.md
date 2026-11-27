---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "length, toUpperCase(), toLowerCase(), includes() y slice(inicio, fin) sobre cadenas; los métodos no cambian la original, devuelven una nueva"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 2.1"
aliases: ["String (JavaScript)"]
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

# String

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

Las cadenas tienen propiedades y métodos para trabajar con texto. No hace falta memorizarlos todos: reconocer el patrón y consultar MDN. **Los métodos no cambian la cadena original**: devuelven un valor nuevo.

## Sintaxis

| Elemento | Qué devuelve | Uso típico |
|---|---|---|
| `length` | Número de caracteres | Comprobar longitud |
| `toUpperCase()` / `toLowerCase()` | Nueva cadena en mayúsculas / minúsculas | Normalizar o presentar |
| `includes(texto)` | `true` / `false` | Saber si aparece una subcadena |
| `slice(inicio, fin)` | Parte de la cadena (sin incluir `fin`) | Extraer fragmentos |
| `trim()` | Sin espacios en los extremos | Limpiar lo que escribe el usuario |

## Ejemplo mínimo

```js
const modulo = "Desarrollo Web en Entorno Cliente";
console.log(modulo.length, modulo.includes("Web"), modulo.slice(0, 10));
const mayus = modulo.toUpperCase();
console.log(modulo === mayus);
```
Salida: `33 true Desarrollo` y `false`: la original no cambió.

## Errores encontrados

- `modulo.toUpperCase();` sin guardar el resultado y esperar que `modulo` cambie.
- `toUppercase()` con `c` minúscula: `TypeError ... is not a function` (JavaScript distingue mayúsculas).
- Pensar que `trim()` convierte a número: quita espacios al principio y al final, pero el resultado sigue siendo texto. (laboratorio, 1)

## Cuándo usarlo frente a alternativas

- `includes` para buscar; `slice` para recortar; `trim` y `toLowerCase` para normalizar antes de comparar.

## Preguntas de repaso
¿Cambia `texto.toUpperCase()` la cadena `texto`?;;No: devuelve una cadena nueva; hay que guardarla (`texto = texto.toUpperCase()`).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objetos-Propiedades-Y-Metodos|Objetos, propiedades y métodos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Depurar-Objetos|Depurar objetos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodos-De-Cadenas|Métodos de cadenas (Python)]]
- Fuente: apuntes de la UD3, «2.1 String · trabajar con texto»
- Laboratorio del aula: experimento 1
