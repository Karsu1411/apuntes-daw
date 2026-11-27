---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "if / elseif / else ejecuta el primer bloque verdadero (el orden importa); switch para valores concretos; en PHP son falsos false, 0, 0.0, \"\", \"0\", null y []"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["if y switch (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# if, elseif y switch en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

Las estructuras de control de PHP son las de C. En una cascada **`if / elseif / else`** se ejecuta el **primer** bloque verdadero y el resto ni se evalúa: el orden importa. `switch` compara una expresión con valores concretos (con `break` en cada `case`). `if` no necesita un booleano: PHP convierte el valor. **Son falsos** `false`, `0`, `0.0`, `""`, **`"0"`**, `null` y `[]`; todo lo demás es verdadero (incluidos `"0.0"` y `" "`).

## Sintaxis

```php
if ($nota >= 9) {
    $r = 'Sobresaliente';
} elseif ($nota >= 5) {          // elseif, junto
    $r = 'Aprobado';
} else {
    $r = 'Suspenso';
}
switch ($rol) {
    case 'admin': $acceso = 'total'; break;
    default:      $acceso = 'básico';
}
```

## Ejemplo mínimo

```php
<?php
function estado_stock(int $unidades): string {
    if ($unidades === 0) return 'Sin stock';
    if ($unidades <= 5)  return 'Stock bajo';
    return 'Stock disponible';
}
foreach ([0, 5, 6] as $u) echo $u, ': ', estado_stock($u), "\n";
var_dump((bool) "0", (bool) "0.0");
```
Salida: `0: Sin stock`, `5: Stock bajo`, `6: Stock disponible`, `bool(false)` y `bool(true)`.

## Errores encontrados

- **Rangos con `switch`** (solución de clase del ejercicio 21): con `case 1: ... case 4:` el 5 cae en `default` y sale "stock disponible". Los rangos van con `if / elseif` y se prueban los bordes (0, 5 y 6).
- El material dice que "cualquier valor distinto de cero es verdadero": también son falsos `""`, `"0"`, `null` y `[]`.

## Cuándo usarlo frente a alternativas

- `if / elseif` para rangos; `switch` (o `match` en PHP 8) para valores concretos.

## Preguntas de repaso
¿Qué valores son falsos en un `if` de PHP?;;`false`, `0`, `0.0`, `""`, `"0"`, `null` y `[]`; todo lo demás es verdadero (incluidos `"0.0"` y `" "`).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Bucles-PHP|Bucles]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Else-If|else if (JavaScript)]]
