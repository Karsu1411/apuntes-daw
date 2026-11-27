---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "switch compara una expresión con valores concretos (case) usando ===; cada case termina en break o sigue al siguiente; default recoge el resto"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 5"
aliases: ["switch (JavaScript)"]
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

# switch

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`switch` compara **una misma expresión** con **valores concretos** (`case`), usando comparación estricta. Cada `case` termina en `break`; **sin `break`, la ejecución sigue en el `case` siguiente** (lo que se aprovecha para que varios `case` compartan bloque). `default` recoge lo que no coincide con ninguno.

## Sintaxis

```js
switch (rol) {
  case "admin":
    mensaje = "Acceso completo";
    break;
  case "usuario":
    mensaje = "Acceso estándar";
    break;
  default:
    mensaje = "Rol desconocido";
}
```

## Ejemplo mínimo

```js
for (const dia of ["lunes", "miércoles", "sábado"]) {
  switch (dia) {
    case "lunes":
    case "miércoles":
    case "viernes":
      console.log(dia, "→ clase de DWEC");
      break;
    default:
      console.log(dia, "→ sin clase");
  }
}
```

## Errores encontrados

- **Olvidar `break`** en un `case`: se ejecuta también el siguiente.
- Usar `switch` para rangos (`case nota >= 9:`): compara con `===` y no funciona como se espera.

## Cuándo usarlo frente a alternativas

- `switch` para valores concretos de una expresión (rol, día, opción de menú); [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Else-If|else if]] para rangos.

## Preguntas de repaso
¿Qué pasa si olvidas `break` en un `case`?;;Que la ejecución sigue en el `case` siguiente.
¿Cuándo usar `switch` en vez de `if`?;;Cuando una misma expresión se compara con varios valores concretos; `if` es mejor para rangos y condiciones compuestas.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Else-If|else if]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-Break|break]]
