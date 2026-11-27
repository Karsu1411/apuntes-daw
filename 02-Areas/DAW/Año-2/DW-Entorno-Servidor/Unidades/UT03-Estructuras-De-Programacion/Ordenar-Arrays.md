---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "sort() ordena valores y renumera las claves; asort() ordena por valor conservando claves; ksort() ordena por clave; explode() parte un texto en array e implode() lo une"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["sort, asort y explode (PHP)"]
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

# Ordenar y convertir arrays

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

Las funciones de ordenación **modifican el array** (lo reciben por referencia): `sort()` ordena los valores y **renumera** las claves (0, 1, 2); `asort()` ordena por valor **conservando** las claves; `ksort()` ordena **por clave**. `explode(separador, texto)` parte un texto en array e `implode(separador, array)` lo une.

## Sintaxis

```php
$n = ['C' => 3, 'A' => 1, 'B' => 2];
sort($n);   // [0 => 1, 1 => 2, 2 => 3]  ← pierde las claves
asort($n);  // ['A' => 1, 'B' => 2, 'C' => 3]
ksort($n);  // por clave
explode(',', 'uno,dos,tres');   // ['uno', 'dos', 'tres']
implode(' · ', ['a', 'b']);      // 'a · b'
```

## Ejemplo mínimo

```php
<?php
$stock = ['café' => 12, 'té' => 3, 'cacao' => 7];
asort($stock);
print_r($stock);
$copia = $stock;
sort($copia);
print_r($copia);
```
Cómo verificarlo: con `asort` siguen los nombres (té, cacao, café); con `sort`, las claves pasan a 0, 1, 2.

## Errores encontrados

- `$ordenado = sort($lista);`: `sort` devuelve `true`, no el array.
- Usar `sort` en un array asociativo: se pierden las claves (el dibujo de la diapositiva lo muestra mal; el texto, bien).

## Cuándo usarlo frente a alternativas

- `asort`/`arsort` para rankings con nombre; `sort` para listas simples; `usort` para criterios propios.

## Preguntas de repaso
Diferencia entre `sort()` y `asort()`;;`sort()` ordena los valores y renumera las claves (0, 1, 2); `asort()` ordena por valor conservando las claves.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Arrays-PHP|Arrays]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Ambito-Y-Referencias-PHP|Ámbito y referencias]]
