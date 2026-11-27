---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "Una regla de negocio es una condición que el servidor comprueba con sus propios datos, nunca con lo que mande el formulario; se escribe como función con su alternativa y su mensaje (RN1 login, RN2 stock del restaurante)"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["Reglas de negocio (DWES)"]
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

# Reglas de negocio

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

Una **regla de negocio** es una condición del dominio ("no se venden más unidades que el stock") que **el servidor comprueba con sus propios datos**, nunca con lo que mande el formulario: el formulario solo propone. Se escribe como una función con nombre, su alternativa y su mensaje de error. El restaurante de clase (`restauranteRN`) es el modelo para RA3: **RN1** valida el login y **RN2** que las unidades del carrito no superen el stock.

## Sintaxis

```php
// RN2: las unidades del carrito más las nuevas no superan el stock
function cabe_en_stock(string $codigo, int $nuevas, array $carrito, array $productos): bool {
    $stock = $productos[$codigo]['stock'] ?? 0;     // dato del SERVIDOR
    $actuales = $carrito[$codigo] ?? 0;
    return $actuales + $nuevas <= $stock;
}
```

## Ejemplo mínimo

```php
<?php
$productos = ['P1' => ['nombre' => 'Café', 'stock' => 5]];
function cabe_en_stock(string $codigo, int $nuevas, array $carrito, array $productos): bool {
    $stock = $productos[$codigo]['stock'] ?? 0;
    return ($carrito[$codigo] ?? 0) + $nuevas <= $stock;
}
$carrito = ['P1' => 3];
var_dump(cabe_en_stock('P1', 2, $carrito, $productos), cabe_en_stock('P1', 3, $carrito, $productos), cabe_en_stock('X', 1, $carrito, $productos));
```
Salida: `true`, `false` y `false` (un producto que no existe tampoco cabe).

## Errores encontrados

- **Regla con datos del cliente** (restaurante de clase): el stock viaja en un `<input type="hidden">` y se compara con lo que llega; se cambia desde las DevTools y se salta RN2. El formulario manda solo el código y las unidades.
- `(int)$_POST['unidades']` convierte "abc" en 0 y deja pasar negativos: `filter_input(..., FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]])`.
- `header()` después de imprimir HTML (login de clase): funciona solo por el búfer de XAMPP.

## Cuándo usarlo frente a alternativas

- Cada regla de RA1 (`RN-01`...) es una función de la capa de negocio, con su caso de error probado.

## Preguntas de repaso
¿Por qué una regla de negocio no puede usar un dato que llega del formulario (como el stock en un campo oculto)?;;Porque el usuario puede cambiarlo con las herramientas del navegador; el servidor comprueba siempre con sus propios datos.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Funciones-PHP|Funciones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Formularios-GET-Y-POST|Formularios]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Arquitectura-De-Tres-Capas|Arquitectura de tres capas (UT01)]]
