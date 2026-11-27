---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "Dentro de una función no existe nada de fuera salvo lo que entra por parámetro (global, desaconsejado); los parámetros van por valor, también los arrays, salvo que lleven & (por referencia)"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["Ámbito y & (PHP)"]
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

# Ámbito y paso por referencia en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

**Ámbito:** dentro de una función no existe nada de fuera salvo lo que entre por **parámetro** (o con `global`, desaconsejado: puede romper bucles externos que usen la misma variable); las superglobales (`$_GET`, `$_SESSION`...) sí se ven. **Paso de parámetros:** por defecto **por valor**, también los arrays: la función trabaja con una **copia**. **Por referencia** (`&$var`), modifica la original. Si la documentación de una función muestra `&` (como `sort(array &$array)`), esa función cambia tus datos.

## Sintaxis

```php
function anadir_valor(array $lista, $x) { $lista[] = $x; }      // copia
function anadir_ref(array &$lista, $x)  { $lista[] = $x; }      // original
```

## Ejemplo mínimo

```php
<?php
$carrito = ['café'];
function anadir_valor(array $c, string $p) { $c[] = $p; }
function anadir_ref(array &$c, string $p) { $c[] = $p; }
anadir_valor($carrito, 'té');
echo count($carrito), "\n";
anadir_ref($carrito, 'té');
echo count($carrito), "\n";
```
Salida: `1` y `2`: solo la versión con `&` cambia el carrito.

## Errores encontrados

- Esperar que una función cambie el array que recibe sin `&` (o sin devolverlo y reasignarlo).
- `global $total` para "ahorrarse" un parámetro: dependencias ocultas.

## Cuándo usarlo frente a alternativas

- Por valor y `return` por defecto (más claro); `&` solo cuando la función tiene que modificar el original a propósito.

## Preguntas de repaso
¿Se modifica un array pasado a una función de PHP sin `&`?;;No: los parámetros van por valor (copia), también los arrays. Con `&$array` sí se modifica el original.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Funciones-PHP|Funciones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Ordenar-Arrays|Ordenar arrays]]
