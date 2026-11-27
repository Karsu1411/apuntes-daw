---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Con ERRMODE_EXCEPTION un error de SQL lanza PDOException y para el script; en producción se captura con try/catch, se guarda con error_log() y el usuario ve un mensaje genérico"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación «Arquitectura segura de datos con PHP y PDO»"
aliases: ["ERRMODE_EXCEPTION (PHP)"]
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

# Modos de error de PDO

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

PDO tiene tres formas de reaccionar a un error de SQL. La correcta es **`ERRMODE_EXCEPTION`**: lanza una **`PDOException`** y el script se para, en lugar de seguir con datos rotos. En desarrollo el error se ve para depurar; en **producción** se captura, se guarda en el log y el usuario solo ve un mensaje genérico, porque el error crudo enseña la estructura de la base de datos.

## Sintaxis

| Modo | Qué hace | Problema |
|---|---|---|
| `PDO::ERRMODE_SILENT` | Falla y sigue | Datos corruptos sin que nadie se entere |
| `PDO::ERRMODE_WARNING` | Avisa y sigue | No para ante errores graves |
| `PDO::ERRMODE_EXCEPTION` | Lanza `PDOException` | El correcto |

```php
try {
    // operaciones con la BD
} catch (PDOException $e) {
    error_log($e->getMessage());                 // el detalle, al log
    echo 'Error interno, inténtalo más tarde.';  // al usuario, nada sensible
}
```

## Ejemplo mínimo

```php
<?php
require_once 'pdo.php';
try {
    $bd = conectar();
    $bd->query('SELECT * FROM tabla_que_no_existe');
} catch (PDOException $e) {
    error_log($e->getMessage());   // SQLSTATE[42S02]: Base table or view not found ...
    exit('Error interno, inténtalo más tarde.');
}
```

Cómo verlo: la página solo dice "Error interno"; el detalle está en el log de PHP (XAMPP: `php_error.log`; Docker: `docker compose logs -f web`).

## Errores encontrados

- Confiar en el modo por defecto: antes de PHP 8.0 era el silencioso (lo que dicen las diapositivas); desde PHP 8.0 es `ERRMODE_EXCEPTION`. Se pone explícito siempre.
- Mostrar `$e->getMessage()` o `print_r($e)` al usuario (lo hace la solución CRUD del aula): enseña tablas y columnas.
- `catch (Exception $e)` alrededor de todo: atrapa también errores de programación; para la BD, `PDOException`.

## Cuándo usarlo frente a alternativas

- **Capturar frente a dejar que falle:** se captura donde se puede responder algo útil (formulario con error, mensaje genérico); el resto se deja subir.
- **Desarrollo frente a producción:** en desarrollo se puede mostrar el error; en producción, solo `error_log()`.

## Preguntas de repaso
Opción de PDO para que cualquier error de SQL lance una excepción
?
```php
PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION
```

¿Qué se hace con una `PDOException` en producción?;;Capturarla, guardar el detalle con `error_log()` y mostrar al usuario un mensaje genérico, sin datos de la BD.
¿Cuál es el modo de error por defecto de PDO?;;Desde PHP 8.0, `ERRMODE_EXCEPTION`; antes, `ERRMODE_SILENT` (lo que dice el material). Por eso se pone explícito.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Conexion-PDO|Conexión PDO]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Transacciones-PDO|Transacciones]]: el `rollBack()` va en el `catch`
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Integridad-Referencial|Integridad referencial]]: un error de clave también es una `PDOException`
