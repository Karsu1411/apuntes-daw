---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "foreach ($array as $valor) o as $clave => $valor recorre cualquier array sin salirse de rango; es la forma natural de recorrer arrays asociativos y de arrays"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["foreach (PHP)"]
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

# foreach

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

`foreach` recorre un array elemento a elemento sin índices ni riesgo de salirse de rango. Con `as $clave => $valor` da a la vez la clave (o el índice) y el contenido. La evolución del recorrido: de dos arrays paralelos con `for` (frágil) a una matriz con `foreach`.

*[imagen no publicada]*

## Sintaxis

```php
foreach ($lista as $valor) { … }
foreach ($productos as $i => $p) {
    echo $i, ': ', $p['nombre'];
}
```

## Ejemplo mínimo

```php
<?php
$productos = [
    ['nombre' => 'Huevos', 'precio' => 3],
    ['nombre' => 'Leche',  'precio' => 1.5],
];
$total = 0;
foreach ($productos as $i => $p) {
    echo $i + 1, ". ", $p['nombre'], ": ", number_format($p['precio'], 2, ',', '.'), " €\n";
    $total += $p['precio'];
}
echo "Total: $total\n";
```
Salida: `1. Huevos: 3,00 €`, `2. Leche: 1,50 €` y `Total: 4.5`.

## Errores encontrados

- Modificar `$valor` dentro del `foreach` esperando cambiar el array: es una copia (hace falta `&$valor` o `$array[$i]`).

## Cuándo usarlo frente a alternativas

- Siempre para recorrer arrays; `for` solo si hace falta controlar el índice (saltos, recorrer al revés).

## Preguntas de repaso
Escribe un `foreach` que dé índice y contenido de `$productos`;;`foreach ($productos as $i => $p) { … }`

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Arrays-PHP|Arrays]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Bucles-PHP|Bucles]]
