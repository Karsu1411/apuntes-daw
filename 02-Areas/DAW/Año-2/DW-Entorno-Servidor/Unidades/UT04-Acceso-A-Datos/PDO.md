---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "PHP Data Objects: interfaz orientada a objetos para trabajar igual con distintos gestores; el objeto PDO es la conexión y PDOStatement la consulta con sus resultados"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación «Arquitectura segura de datos con PHP y PDO» e infografía «Acceso a bases de datos en PHP con PDO»"
aliases: ["PDO (PHP)"]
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

# PDO

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

**PDO** (*PHP Data Objects*) es la capa entre PHP y la base de datos: una interfaz orientada a objetos que trabaja de la misma forma con distintos gestores (MySQL, MariaDB, PostgreSQL, SQLite...). El usuario nunca toca la base de datos: la aplicación habla con PDO y PDO con el motor. Dos objetos: **`PDO`**, la conexión (`$bd`), y **`PDOStatement`**, una consulta preparada o ejecutada con sus resultados (`$stmt`).

*[imagen no publicada]*

## Sintaxis

Flujo de trabajo: **conectar** (crear el `PDO`) → **preparar** (opcional, con parámetros) → **ejecutar** (`execute()` o `query()`) → **recuperar** (solo en `SELECT`: `fetch()`, `fetchAll()` o `foreach`).

| Método | Hace |
|---|---|
| `prepare($sql)` | Prepara una consulta con parámetros |
| `execute($params)` | Ejecuta la consulta preparada (devuelve `true`/`false`, no las filas) |
| `query($sql)` | Prepara y ejecuta una consulta sin parámetros |
| `exec($sql)` | Ejecuta `INSERT`, `UPDATE` o `DELETE` sin parámetros y devuelve las filas afectadas |
| `fetch()` · `fetchAll()` | Siguiente fila · todas las filas |
| `rowCount()` | Filas afectadas |
| `lastInsertId()` | Id generado por `AUTO_INCREMENT` |
| `beginTransaction()` · `commit()` · `rollBack()` · `inTransaction()` | [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Transacciones-PDO\|Transacciones]] |

## Ejemplo mínimo

```php
<?php
$bd = new PDO('mysql:host=localhost;port=3306;dbname=tienda_online;charset=utf8mb4', 'root', '');
$stmt = $bd->query('SELECT codigo, nombre FROM producto');   // PDOStatement
foreach ($stmt as $fila) {                                    // PDOStatement se recorre con foreach
    echo $fila['codigo'], ' ', $fila['nombre'], "\n";
}
```

Con `tienda.sql` del aula cargado, salen `PR1 Raton`, `PR2 Teclado` y `PR3 Pantalla`.

## Errores encontrados

- Esperar las filas de `execute()`: devuelve `true` o `false`; las filas se piden después con `fetch()`/`fetchAll()`.
- Usar `mysql_*` de tutoriales antiguos: no existe desde PHP 7.

## Cuándo usarlo frente a alternativas

| | `mysql_*` | `mysqli` | PDO |
|---|---|---|---|
| Estado | Eliminado en PHP 7 | Activo | Recomendado en DAW |
| Motores | MySQL | MySQL y MariaDB | Muchos con la misma API |
| Parámetros con nombre (`:p`) | — | No | Sí |
| Parámetros posicionales (`?`), transacciones, excepciones | — | Sí | Sí |

## Preguntas de repaso
¿Por qué se usa PDO y no mysqli?;;PDO abstrae el motor (la misma API para MySQL, PostgreSQL, SQLite...) y admite parámetros con nombre; mysqli solo vale para MySQL/MariaDB.
¿Qué representan los objetos `PDO` y `PDOStatement`?;;`PDO`, la conexión con la base de datos; `PDOStatement`, una consulta preparada o ejecutada y sus resultados.
Los cuatro pasos del flujo de trabajo con PDO;;Conectar, preparar (opcional), ejecutar y recuperar resultados (solo en SELECT).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Conexion-PDO|Conexión PDO]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Query-Exec-Y-Prepare|query, exec y prepare]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Recuperar-Resultados|Recuperar resultados]]
