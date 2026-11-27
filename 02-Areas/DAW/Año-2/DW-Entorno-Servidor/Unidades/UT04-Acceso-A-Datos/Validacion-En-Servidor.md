---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Los datos que llegan del formulario se validan en PHP antes de tocar la base de datos (obligatorios, tipos, rangos), porque la validación HTML se salta; los errores vuelven al formulario"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), enunciado de RA6 (fase 5) y solución CRUD «Tienda online»"
aliases: ["Validar datos con filter_input (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/seguridad, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Validación en servidor

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

La validación del navegador (`required`, `type="number"`) se salta con las DevTools o con `curl`, así que **el servidor vuelve a comprobarlo todo** antes de llegar a la base de datos: que estén los campos obligatorios, que los números sean números y estén en rango. Si algo falla, no se toca la BD y el formulario se vuelve a mostrar con los errores.

## Sintaxis

```php
$codigo = trim($_POST['codigo'] ?? '');
$precio = filter_input(INPUT_POST, 'precio', FILTER_VALIDATE_FLOAT);                               // float, false o null
$stock  = filter_input(INPUT_POST, 'stock', FILTER_VALIDATE_INT, ['options' => ['min_range' => 0]]);

$errores = [];
if ($codigo === '')                          $errores[] = 'El código es obligatorio.';
if ($precio === false || $precio === null || $precio <= 0) $errores[] = 'El precio no es válido.';
if ($stock === false || $stock === null)     $errores[] = 'El stock no es válido.';
```

`filter_input` devuelve el valor convertido, `false` si no pasa el filtro y `null` si el campo no se envió.

## Ejemplo mínimo

```php
<?php
$_POST = ['codigo' => ' PR4 ', 'precio' => '12,50', 'stock' => '-3'];   // simulación
$codigo = trim($_POST['codigo']);
$precio = filter_var($_POST['precio'], FILTER_VALIDATE_FLOAT);
$stock  = filter_var($_POST['stock'], FILTER_VALIDATE_INT, ['options' => ['min_range' => 0]]);
var_dump($codigo, $precio, $stock);   // string(3) "PR4", bool(false), bool(false)
```

`filter_var` hace lo mismo que `filter_input` sobre una variable (útil para probar); `"12,50"` falla porque el filtro espera punto decimal.

## Errores encontrados

- Validar solo en el navegador.
- Comprobar `isset()` y `!== ''` pero no el tipo (como la solución CRUD del aula): `precio = "abc"` llega a la BD y falla allí.
- `if (!$stock)` para detectar un error: el `0` válido también es "falso"; se compara con `=== false`.
- Decimales con coma: `FILTER_VALIDATE_FLOAT` no acepta `12,50`; se reemplaza la coma por punto antes (`str_replace(',', '.', ...)`) o se avisa al usuario.
- Pasar el error por la URL (`?error=1`, como el `add_producto.php` del aula): vale, pero se pierden los datos escritos; mostrar el formulario con los errores y los valores es mejor para el usuario.

## Cuándo usarlo frente a alternativas

- **Validar en el servidor frente a confiar en la restricción de la BD:** la BD es la última barrera (tipos, `NOT NULL`, claves), pero da errores feos; la validación en PHP da mensajes claros. Las reglas de negocio (stock suficiente, estado del pedido) van en la [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Capa-De-Acceso-A-Datos|capa de negocio]].

## Preguntas de repaso
¿Por qué no basta la validación HTML de un formulario?;;Porque el usuario puede saltársela (DevTools, `curl`): el servidor tiene que validar todo de nuevo.
¿Qué devuelve `filter_input()` si el valor no pasa el filtro y si el campo no existe?;;`false` si no pasa el filtro; `null` si el campo no se envió.
Valida con `filter_input` que `stock` del POST sea un entero mayor o igual que 0;;`filter_input(INPUT_POST, 'stock', FILTER_VALIDATE_INT, ['options' => ['min_range' => 0]])`

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida]]: la otra cara (salida)
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/CRUD-Modular|CRUD modular]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03]]: formularios GET y POST
