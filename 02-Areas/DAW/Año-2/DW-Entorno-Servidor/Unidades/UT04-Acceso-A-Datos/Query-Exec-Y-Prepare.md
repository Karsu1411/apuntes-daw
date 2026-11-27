---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "query() ejecuta un SELECT fijo y devuelve un PDOStatement; exec() ejecuta INSERT, UPDATE o DELETE fijos y devuelve las filas afectadas; prepare() + execute() para todo lo que lleve datos variables"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), infografía «Acceso a bases de datos en PHP con PDO»"
aliases: ["query exec prepare (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/base-de-datos, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# query, exec y prepare

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

PDO tiene tres formas de lanzar SQL y la elección depende de dos cosas: si la consulta lleva **datos variables** y si **devuelve filas**. Con datos variables, siempre `prepare()` + `execute()`.

## Sintaxis

| Método | Uso | Devuelve |
|---|---|---|
| `query($sql)` | Consultas fijas, sin parámetros (`SELECT`) | `PDOStatement` (iterable) |
| `exec($sql)` | `INSERT`, `UPDATE`, `DELETE` fijos, sin resultados | Número de filas afectadas (`int`) |
| `prepare($sql)` + `execute($params)` | Cualquier consulta con parámetros | `PDOStatement` (iterable) |

## Ejemplo mínimo

```php
<?php
require_once 'pdo.php';
$bd = conectar();
$todos = $bd->query('SELECT codigo, nombre FROM producto ORDER BY nombre')->fetchAll();   // fija
$n = $bd->exec("UPDATE pedido SET estado = 'PENDIENTE' WHERE estado = ''");              // fija, sin filas
$stmt = $bd->prepare('SELECT nombre FROM producto WHERE precio < ?');                     // variable
$stmt->execute([$_GET['max'] ?? 50]);
echo count($todos), ' productos, ', $n, ' pedidos corregidos, ', count($stmt->fetchAll()), " baratos\n";
```

## Errores encontrados

- `query()` o `exec()` con una variable del usuario dentro: vuelve la [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Inyeccion-SQL|inyección SQL]].
- Esperar filas de `exec()`: devuelve un número.
- Comparar `exec()` con `false` usando `==`: `0` filas afectadas también es "falso"; se compara con `=== false` (o se usan excepciones).

## Cuándo usarlo frente a alternativas

- `query()` para listados sin filtros del usuario; `exec()` para mantenimiento fijo (rara vez en una aplicación); `prepare()` para todo lo demás, incluidos los `SELECT` con `WHERE` sobre datos del usuario.

## Preguntas de repaso
¿Qué devuelve `exec()` y cuándo se usa?;;El número de filas afectadas; para INSERT, UPDATE o DELETE sin parámetros.
¿Cuándo vale `query()` y cuándo hace falta `prepare()`?;;`query()` solo para consultas fijas sin datos externos; con cualquier dato variable, `prepare()` + `execute()`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Sentencias-Preparadas|Sentencias preparadas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Recuperar-Resultados|Recuperar resultados]]
