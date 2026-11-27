---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Un programa que no da error no está necesariamente bien: se prueba con el caso normal, el límite y uno de fuera; para edad >= 18, con 20, 18 y 17"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 7"
aliases: ["Casos de prueba (JavaScript)"]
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

# Casos de prueba

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Que un programa no dé error **no significa que esté bien**. Se prueba con tres tipos de caso: el **normal** (un valor típico), el **límite** (justo en la frontera de la condición) y uno **de fuera** (lo que no debería aceptarse). En las tareas y el examen se pide además **predecir antes de ejecutar**.

## Sintaxis

| Condición | Normal | Límite | De fuera |
|---|---|---|---|
| `edad >= 18` | 20 | 18 | 17 |
| Entero entre 1 y 10 | 6 | 1 y 10 | 0, 11 y `"hola"` |

## Ejemplo mínimo

```js
function esMayor(edad) { return edad >= 18; }
for (const [entrada, esperado] of [[20, true], [18, true], [17, false]]) {
  const ok = esMayor(entrada) === esperado;
  console.log(entrada, ok ? "OK" : "FALLA");
}
```
Salida: los tres `OK`. Cambia a `edad > 18` y el caso límite falla.

## Errores encontrados

- **Pensar que "no da error" es "está bien".**
- Probar solo el caso normal: los errores de `>` frente a `>=` y de uno de más solo salen en el límite.

## Cuándo usarlo frente a alternativas

- Antes de dar por terminado cualquier `if` o bucle; en DWES y Python, igual.

## Preguntas de repaso
¿Qué tres casos de prueba hacen falta para `edad >= 18`?;;Uno normal (20), el límite (18) y uno de fuera (17).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Error|Tipos de error]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Depuracion-Con-Breakpoints|Depuración con breakpoints]]
