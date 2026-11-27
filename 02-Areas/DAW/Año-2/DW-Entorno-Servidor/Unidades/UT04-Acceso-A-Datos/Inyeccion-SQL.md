---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Meter texto del usuario dentro del SQL deja que cambie la consulta (' OR 1=1 --); se evita con sentencias preparadas, nunca concatenando"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación «Arquitectura segura de datos con PHP y PDO»"
aliases: ["Inyección SQL (PHP)"]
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

# Inyección SQL

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

La **inyección SQL** ocurre cuando el texto que escribe el usuario se concatena dentro de una consulta y el motor no distingue el código del programador de los datos: el usuario puede cambiar la lógica de la consulta (saltarse un login, leer o borrar tablas). La solución no es "limpiar" el texto, sino no mezclarlo nunca con el SQL: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Sentencias-Preparadas|sentencias preparadas]].

## Sintaxis

Vulnerable (concatenación):

```php
$sql = "SELECT * FROM usuario WHERE email = '" . $_POST['email'] . "'";
```

Si el usuario escribe `x@x.com' OR 1=1 -- `, la consulta queda:

```sql
SELECT * FROM usuario WHERE email = 'x@x.com' OR 1=1 -- '
```

`OR 1=1` es siempre verdadero y `--` comenta el resto: devuelve todos los usuarios.

## Ejemplo mínimo

```php
<?php
require_once 'pdo.php';
$bd = conectar();
$codigo = "PR1' OR '1'='1";   // lo que "escribe" el usuario

$mal = $bd->query("SELECT nombre FROM producto WHERE codigo = '$codigo'")->fetchAll();
echo count($mal), "\n";        // 3: la condición se ha roto

$stmt = $bd->prepare('SELECT nombre FROM producto WHERE codigo = ?');
$stmt->execute([$codigo]);
echo count($stmt->fetchAll()), "\n";   // 0: busca un código que se llama literalmente así
```

## Errores encontrados

- Pensar que `$_GET`/`$_POST` "de un formulario propio" son seguros: el usuario puede mandar cualquier cosa (DevTools, `curl`).
- Concatenar "solo" números o nombres de columna: los datos siempre con marcadores; los nombres de tabla o columna no se pueden parametrizar y se eligen de una lista blanca.
- Confundir la defensa: `htmlspecialchars()` protege la salida HTML (XSS), no el SQL.

## Cuándo usarlo frente a alternativas

- **Sentencias preparadas frente a escapar a mano** (`addslashes`, `quote()`): las preparadas separan consulta y datos por diseño; escapar a mano depende de no olvidarse nunca.

## Preguntas de repaso
¿Qué es la inyección SQL?;;Meter texto del usuario en la consulta de forma que cambie su lógica (ej. `' OR 1=1 --`), porque el motor no distingue el código de los datos.
¿Qué hacen `OR 1=1` y `--` en una inyección SQL?;;`OR 1=1` hace la condición siempre verdadera; `--` comenta el resto de la consulta original.
¿`htmlspecialchars()` protege de la inyección SQL?;;No: protege la salida HTML de XSS. Contra la inyección SQL, sentencias preparadas.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Sentencias-Preparadas|Sentencias preparadas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida]]: la otra mitad, hacia el HTML
