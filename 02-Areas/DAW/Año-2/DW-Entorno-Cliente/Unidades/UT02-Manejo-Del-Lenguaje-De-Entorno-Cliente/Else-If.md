---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Cadena if / else if / else para rangos y condiciones compuestas: se entra en la primera condición verdadera, así que el orden importa (de más a menos exigente)"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 5"
aliases: ["else if (JavaScript)"]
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

# else if

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Una cadena `if / else if / else` elige entre varios caminos. Se entra en la **primera** condición verdadera y las demás ya no se miran, así que **el orden importa**: de la más exigente a la menos.

## Sintaxis

```js
if (nota >= 9) {
  resultado = "Sobresaliente";
} else if (nota >= 7) {
  resultado = "Notable";
} else if (nota >= 5) {
  resultado = "Aprobado";
} else {
  resultado = "No superado";
}
```

## Ejemplo mínimo

```js
for (const nota of [9.5, 7, 6.99, 5, 4.99]) {
  let r;
  if (nota >= 9) r = "Sobresaliente";
  else if (nota >= 7) r = "Notable";
  else if (nota >= 5) r = "Aprobado";
  else r = "No superado";
  console.log(nota, r);
}
```
Salida: Sobresaliente, Notable, Aprobado, Aprobado, No superado.

## Errores encontrados

- **Condiciones en mal orden:** con `nota >= 5` arriba, un 9,5 sale "Aprobado".
- Escribir `elif` (Python) o `elseif` (PHP): en JavaScript es `else if`.

## Cuándo usarlo frente a alternativas

- Rangos y condiciones compuestas; para comparar una expresión con valores concretos, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Switch|switch]].

## Preguntas de repaso
¿Por qué importa el orden en una cadena `if / else if`?;;Porque se ejecuta el primer bloque cuya condición es verdadera; si `nota >= 5` va antes que `nota >= 9`, un 9,5 sale "Aprobado".

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-If-Else|if / else]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Switch|switch]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Casos-De-Prueba|Casos de prueba]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif (Python)]]
