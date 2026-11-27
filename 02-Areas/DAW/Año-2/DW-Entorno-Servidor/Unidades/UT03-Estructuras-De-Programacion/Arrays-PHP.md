---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "Los arrays de PHP son mapas clave → valor: indexados, asociativos o anidados; $a[$k] ?? defecto para claves que pueden no existir; print_r legible, var_dump con tipos"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["Arrays (PHP)"]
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

# Arrays en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

En PHP un array es siempre un **mapa clave → valor**: **indexado** (claves 0, 1, 2...), **asociativo** (claves con nombre) o **multidimensional** (arrays dentro de arrays, como una tabla de productos). `$_GET`, `$_POST`, `$_FILES`, `$_COOKIE` y `$_SESSION` son arrays: el puente entre la petición HTTP y la lógica. Para una clave que puede no existir, `$array['clave'] ?? 'por defecto'`. Para inspeccionar, `print_r()` (legible) o `var_dump()` (con tipos), dentro de `<pre>`.

## Sintaxis

```php
$lista = ['Huevos', 'Leche'];                      // indexado
$alumno = ['nombre' => 'Ana', 'nota' => 7.5];      // asociativo
$productos = [                                      // multidimensional
    ['nombre' => 'Huevos', 'precio' => 3],
    ['nombre' => 'Leche',  'precio' => 1.5],
];
echo $productos[1]['precio'];                       // 1.5
$lista[] = 'Pan';                                   // añadir al final
count($lista);                                      // 3
```

## Ejemplo mínimo

```php
<?php
$alumno = ['nombre' => 'Ana', 'nota' => 7.5];
echo $alumno['grupo'] ?? 'Sin grupo', "\n";
$alumno['grupo'] = 'DAW2';
print_r($alumno);
```
Salida: `Sin grupo` y el array con las tres claves.

## Errores encontrados

- El material dice que una clave inexistente es un error fatal: en PHP 8 es un **aviso** (`Warning: Undefined array key`), vale `null` y el script sigue. Igualmente se comprueba con `??` o `isset()`.
- Dos arrays "paralelos" (nombres en uno, precios en otro): frágiles. Mejor un array de arrays asociativos.

## Cuándo usarlo frente a alternativas

- Indexado para listas; asociativo para un registro; multidimensional para varios registros (como lo que devolverá la base de datos en la UT04).

## Preguntas de repaso
¿Qué pasa en PHP 8 al leer una clave de array que no existe y cómo se evita?;;Un aviso `Undefined array key` y el valor es `null` (el script sigue); se evita con `$a['k'] ?? 'defecto'` o `isset()`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Foreach|foreach]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Ordenar-Arrays|Ordenar arrays]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Lista-De-Diccionarios|Lista de diccionarios (Python)]]
