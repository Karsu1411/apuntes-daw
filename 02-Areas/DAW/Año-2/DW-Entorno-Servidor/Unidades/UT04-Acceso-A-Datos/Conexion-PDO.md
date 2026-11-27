---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "new PDO(dsn, usuario, clave, opciones) con el DSN mysql:host=...;port=...;dbname=...;charset=utf8mb4; se crea en un solo archivo (pdo.php) que el resto incluye con require_once"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación «Arquitectura segura de datos con PHP y PDO»"
aliases: ["Conexión PDO (PHP)"]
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

# Conexión PDO

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

La conexión es un objeto `PDO` que se crea con un **DSN** (motor, host, puerto, base de datos y juego de caracteres), el usuario, la contraseña y un array de opciones. Se define **en un único archivo** (`pdo.php` o `config.php`) que el resto incluye: así host, base de datos y credenciales se cambian en un solo sitio.

## Sintaxis

```php
$bd = new PDO(
    'mysql:host=localhost;port=3306;dbname=tienda_online;charset=utf8mb4',  // DSN
    'usuario',
    'clave',
    [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,  // errores como excepciones
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,        // filas como arrays asociativos
    ]
);
```

| Parte del DSN | Valor |
|---|---|
| `mysql:` | Motor (driver) |
| `host=` | Servidor: `localhost` en XAMPP; `db` en mi Docker |
| `port=` | 3306 (en MAMP, 8889) |
| `dbname=` | Base de datos |
| `charset=utf8mb4` | Juego de caracteres (tildes, ñ, emojis) |

## Ejemplo mínimo

```php
<?php
// pdo.php: el único sitio con la conexión
function conectar(): PDO {
    return new PDO('mysql:host=localhost;port=3306;dbname=tienda_online;charset=utf8mb4', 'root', '', [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);
}
```

```php
<?php
// productos.php
require_once 'pdo.php';
$bd = conectar();
echo $bd->query('SELECT COUNT(*) FROM producto')->fetchColumn();   // 3 con tienda.sql
```

## Errores encontrados

- `SQLSTATE[HY000] [1045] Access denied for user`: usuario o contraseña mal, o el usuario de MariaDB creado con `@localhost` cuando se conecta desde otro contenedor (en Docker se crea con `@'%'`).
- `SQLSTATE[HY000] [2002]`: no se llega al servidor (host o puerto mal, MySQL parado; en Docker el host es `db`, no `localhost`).
- `Unknown database`: el `dbname` no existe; falta importar el `.sql`.
- Las soluciones del aula escriben `host=localhost:3306`; la forma documentada separa el puerto: `host=localhost;port=3306`.
- Sin `charset=utf8mb4`, tildes y ñ pueden salir mal.
- Crear una conexión nueva en cada función (como hacen las soluciones del aula con `conectar()` dentro de cada una): funciona, pero abre varias conexiones por petición; mejor crearla una vez y pasarla.

## Cuándo usarlo frente a alternativas

- **`require_once` frente a `include`:** `require_once` para el archivo de conexión: si falta, error fatal (no tiene sentido seguir), y no se carga dos veces.
- **Opciones en el constructor frente a `setAttribute()`:** en el constructor quedan todas juntas; `$bd->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION)` hace lo mismo después.

## Preguntas de repaso
Escribe la conexión PDO a la base de datos `tienda_online` en localhost, usuario `root` sin contraseña, en utf8mb4;;`$bd = new PDO('mysql:host=localhost;port=3306;dbname=tienda_online;charset=utf8mb4', 'root', '');`
¿Para qué se centraliza la conexión en un `pdo.php` incluido con `require_once`?;;Para que toda la aplicación use el mismo host, base de datos y credenciales, y se cambien en un solo sitio.
Diferencia entre `require`, `include` y `require_once`;;`require` da error fatal si falta el archivo; `include` solo un aviso y sigue; `require_once` además no lo carga dos veces.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Modos-De-Error-PDO|Modos de error de PDO]]: la opción `ATTR_ERRMODE`
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Capa-De-Acceso-A-Datos|Capa de acceso a datos]]: dónde vive `conectar()`
- Docker para DWES: el host `db`
