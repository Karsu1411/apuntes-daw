---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "prepare() manda la consulta con marcadores (:nombre o ?) y el motor la analiza vacía; execute() manda los datos aparte, que nunca se interpretan como SQL"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación «Arquitectura segura de datos con PHP y PDO» e infografía PDO"
aliases: ["prepare y execute (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/base-de-datos, tema/seguridad, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Sentencias preparadas

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

Una **sentencia preparada** separa la consulta de los datos: `prepare()` envía el SQL con **marcadores** y el motor lo analiza vacío; `execute()` envía después los valores, que se tratan siempre como datos. Así la [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Inyeccion-SQL|inyección SQL]] es imposible. Se usa con **cualquier dato externo** (formularios, URL, cookies), también para leer.

## Sintaxis

```php
// Marcadores con nombre: array asociativo (los dos puntos en la clave son opcionales)
$stmt = $bd->prepare('INSERT INTO producto (codigo, nombre, precio, stock) VALUES (:codigo, :nombre, :precio, :stock)');
$stmt->execute(['codigo' => $codigo, 'nombre' => $nombre, 'precio' => $precio, 'stock' => $stock]);

// Marcadores posicionales: array en el mismo orden que los ?
$stmt = $bd->prepare('DELETE FROM producto WHERE codigo = ?');
$stmt->execute([$codigo]);
```

`execute()` devuelve `true`/`false`; con `ERRMODE_EXCEPTION`, si falla lanza `PDOException`. `rowCount()` dice cuántas filas cambiaron.

## Ejemplo mínimo

```php
<?php
require_once 'pdo.php';
$bd = conectar();
$stmt = $bd->prepare('UPDATE producto SET stock = :stock WHERE codigo = :codigo');
$stmt->execute(['stock' => 180, 'codigo' => 'PR1']);
echo $stmt->rowCount(), " fila(s) modificada(s)\n";   // 1
$stmt->execute(['stock' => 180, 'codigo' => 'NOEXISTE']);
echo $stmt->rowCount(), "\n";                         // 0: no hay ese código (no es un error)
```

La misma sentencia preparada se reutiliza con otros valores.

## Errores encontrados

- `SQLSTATE[HY093]: Invalid parameter number`: el número o los nombres de los parámetros no coinciden con los marcadores.
- Mezclar `:nombre` y `?` en la misma consulta: no se puede.
- Poner comillas alrededor del marcador (`':codigo'`): se convierte en texto literal.
- Usar marcadores para nombres de tabla, columna u `ORDER BY`: solo valen para valores.
- Esperar un error si el `WHERE` no encuentra nada: no lo hay; se comprueba con `rowCount()` o con un `SELECT` previo.

## Cuándo usarlo frente a alternativas

- **Con nombre frente a posicionales:** con nombre cuando hay muchos parámetros (se leen mejor y el orden da igual); `?` en consultas cortas.
- **`prepare` frente a `query`:** `prepare` siempre que entre un dato que no escribe el programador ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Query-Exec-Y-Prepare|query, exec y prepare]]).

## Preguntas de repaso
¿Cómo impiden las sentencias preparadas la inyección SQL?;;`prepare()` manda la consulta con marcadores y el motor la analiza vacía; `execute()` manda los datos aparte, que nunca se interpretan como SQL.
Escribe un INSERT preparado con marcadores con nombre para `codigo` y `nombre` en la tabla `producto`;;`$stmt = $bd->prepare('INSERT INTO producto (codigo, nombre) VALUES (:codigo, :nombre)'); $stmt->execute(['codigo' => $codigo, 'nombre' => $nombre]);`
¿Qué indica `SQLSTATE[HY093]: Invalid parameter number`?;;Que los parámetros pasados a `execute()` no coinciden en número o nombre con los marcadores.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Inyeccion-SQL|Inyección SQL]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Query-Exec-Y-Prepare|query, exec y prepare]]
