---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-29
resumen: "Usuarios y roles en un fichero JSON con las contraseñas como hash (password_hash), fuera de htdocs o protegido con .htaccess; se lee con file_get_contents y json_decode y se comprueba con password_verify"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), infografía «Autenticación segura con JSON» (2026-11-23)"
aliases: ["Autenticación con JSON (PHP)", "usuarios.json (PHP)"]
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

# Autenticación con JSON

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

Para una aplicación **sin base de datos**, los usuarios se pueden guardar en un fichero `usuarios.json`: la clave es el nombre de usuario y cada uno tiene su contraseña **como hash** y su **rol**. Tres reglas de seguridad:

1. La contraseña nunca en claro: se guarda con `password_hash()` y se comprueba con `password_verify()`.
2. El fichero no se puede descargar desde el navegador: **fuera de `htdocs`** (opción A) o dentro, con un `.htaccess` que lo prohíba (opción B).
3. El acceso se controla en el servidor, con la [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|sesión]] (el rol va en `$_SESSION`).

Fuente: infografía «Autenticación segura con JSON».

```text
Opción A                              Opción B
/opt/lampp/                           htdocs/MiAplicacion/datos/
├── htdocs/MiAplicacion/ (pública)    ├── usuarios.json
└── datos/usuarios.json (no pública)  └── .htaccess  →  Require all denied
```

## Sintaxis

```php
$hash = password_hash($password, PASSWORD_DEFAULT);       // al crear el usuario
file_put_contents($ruta, json_encode($usuarios));         // guardar el fichero

$usuarios = json_decode(file_get_contents($ruta), true);  // true: array asociativo, no objeto
if (isset($usuarios[$usuario]) && password_verify($password, $usuarios[$usuario]['password'])) {
    $_SESSION['usuario'] = $usuario;
    $_SESSION['rol'] = $usuarios[$usuario]['rol'];
}
```

## Ejemplo mínimo

`datos/usuarios.json` creado con `password_hash('secreta', PASSWORD_DEFAULT)` y `app/login.php`:

```php
<?php
$ruta = __DIR__ . '/../datos/usuarios.json';
$usuarios = json_decode(file_get_contents($ruta), true);
foreach ([['ana', 'secreta'], ['ana', 'otra'], ['pepe', 'secreta']] as [$usuario, $password]) {
    if (isset($usuarios[$usuario]) && password_verify($password, $usuarios[$usuario]['password'])) {
        echo "$usuario / $password: correcto, rol ", $usuarios[$usuario]['rol'], "\n";
    } else {
        echo "$usuario / $password: incorrecto\n";
    }
}
```

Salida con PHP 8.0 (comprobado el 2026-11-29); en el fichero solo hay `{"ana":{"password":"$2y$10$…","rol":"editor"}}`:

```text
ana / secreta: correcto, rol editor
ana / otra: incorrecto
pepe / secreta: incorrecto
```

## Errores encontrados

- **La errata del material:** el bloque 3 de la infografía escribe `password_verify($password, $uuarios[$uuario]['password'])`. Con `$uuarios` sin definir, `password_verify()` recibe `null` y nunca da `true`. Lo correcto es `$usuarios[$usuario]` (apuntado en Errores de examen del MOC).
- **`json_decode()` sin `true`:** devuelve objetos (`$u->ana->password`) y el `$usuarios['ana']` de la infografía falla.
- **Dejar `usuarios.json` en una carpeta pública sin `.htaccess`:** cualquiera lo descarga con su URL y se lleva los hashes y los roles.
- **`.htaccess` en un servidor con `AllowOverride None`:** Apache lo ignora y el fichero sigue público. XAMPP y la imagen de Docker del entorno lo permiten; hay que comprobarlo pidiendo la URL (debe dar 403).
- **Comparar contraseñas con `===` o guardarlas en claro:** ver [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-Sesiones|Autenticación con sesiones]].

## Cuándo usarlo frente a alternativas

| | Fichero JSON | Tabla en la base de datos |
|---|---|---|
| Cuándo | Aplicación sin BD, pocos usuarios que casi no cambian (un panel de administración) | La aplicación ya tiene BD o los usuarios se registran solos |
| Altas | Leer, cambiar el array y reescribir el fichero entero; dos altas a la vez pueden pisarse | Un `INSERT`; la BD controla la concurrencia |
| Usuarios únicos | Lo garantiza la clave del array | `UNIQUE` en la columna |
| Funciones de contraseña | `password_hash` / `password_verify` | Las mismas |

La infografía lo vende como "seguro y escalable": es seguro si se protege el fichero, pero con muchos usuarios o registros frecuentes la base de datos escala mejor. En la entrega del RA4 los usuarios van en la tabla `cliente` por eso.

## Preguntas de repaso
Escribe la comprobación de usuario y contraseña con `$usuarios` leído de un JSON;;`if (isset($usuarios[$usuario]) && password_verify($password, $usuarios[$usuario]['password'])) { $_SESSION['rol'] = $usuarios[$usuario]['rol']; }`
¿Dónde se guarda `usuarios.json` para que no se pueda descargar, y qué pone el `.htaccess` de la opción B?;;Fuera de `htdocs` (opción A) o dentro con un `.htaccess` que contenga `Require all denied` (opción B).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-Sesiones|Autenticación con sesiones]]: el mismo login con la sesión, el hash y las guardias
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]]
- Infografía «Autenticación segura con JSON» (fuente)
