---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Login con password_verify() contra un hash, el usuario en $_SESSION tras regenerar el id, y cada página privada comprueba la sesión al principio y si no redirige al login"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4): infografía «Autenticación segura con JSON» (2026-11-23) para password_hash, password_verify y roles; el enunciado de RA2 (login y logout); session_regenerate_id y el mensaje único, elaboración propia"
aliases: ["Autenticación con sesiones (PHP)"]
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

# Autenticación con sesiones

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

El patrón de login de una aplicación PHP junta lo de toda la unidad:

1. **Login** (POST): se compara la contraseña con su **hash** (`password_verify()`), nunca en claro.
2. Si es correcta: `session_regenerate_id(true)` ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|secuestro de sesión]]), el usuario a `$_SESSION` y redirección ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|PRG]]).
3. **Cada página privada** empieza comprobando la sesión; sin usuario, redirige al login y corta.
4. **Salir:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cerrar-Sesion|logout completo]].
5. **Roles:** el rol del usuario se guarda también en `$_SESSION['rol']` (nunca en una cookie) y cada página comprueba el que necesita. Con los usuarios en un fichero, ver [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-JSON|Autenticación con JSON]].

> [!note] Ampliado
> `password_hash()`, `password_verify()` y el rol en `$_SESSION` están en la infografía «Autenticación segura con JSON» (2026-11-23); antes de esa fecha eran elaboración propia. Siguen siendo elaboración propia `session_regenerate_id(true)` (ver [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|Secuestro de sesión]]) y el mensaje único de error.

## Sintaxis

```php
// guardar la contraseña (al dar de alta el usuario)
$hash = password_hash($clave, PASSWORD_DEFAULT);

// comprobarla en el login
if (password_verify($clave, $hash)) { /* correcta */ }

// guardia al principio de cada página privada
session_start();
if (!isset($_SESSION['usuario'])) {
    header('Location: login.php');
    exit;
}
```

## Ejemplo mínimo

```php
<?php
$hash = password_hash('prueba', PASSWORD_DEFAULT);
var_dump(password_verify('prueba', $hash));   // bool(true)
var_dump(password_verify('Prueba', $hash));   // bool(false)
echo $hash === password_hash('prueba', PASSWORD_DEFAULT) ? 'iguales' : 'distintos', "\n";   // distintos: cada hash lleva su sal
```

Cómo verificarlo: ejecútalo dos veces; el hash cambia cada vez y `password_verify()` sigue dando `true`.

## Errores encontrados

- **Comparar hashes con `===`:** cada `password_hash()` da un resultado distinto (lleva sal); se compara siempre con `password_verify()`.
- **Guardia sin `exit`:** `header()` no para el script, y la página privada se pinta igual debajo de la redirección.
- **Mensajes distintos para "no existe el usuario" y "contraseña incorrecta":** dan pistas a un atacante. Uno solo: "Usuario o contraseña incorrectos".
- **Guardar la contraseña en la sesión:** basta con el usuario (o su id).

## Cuándo usarlo frente a alternativas

- **Sesión** para saber quién está dentro; nunca una cookie `usuario=ana`, que se cambia desde DevTools ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|cookies]]).
- Guardia en un archivo común (`require_once 'auth.php';`) cuando hay varias páginas privadas.

## Preguntas de repaso
¿Cómo se comprueba una contraseña guardada como hash?;;Con `password_verify($clave, $hash)`; nunca comparando hashes con `===`, porque cada `password_hash()` lleva una sal distinta.
Escribe la guardia del principio de una página privada;;`session_start(); if (!isset($_SESSION['usuario'])) { header('Location: login.php'); exit; }`

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-JSON|Autenticación con JSON]]: los usuarios en un fichero en vez de en la BD
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Expiracion-De-Sesion|Expiración de la sesión]]: cerrar la sesión tras un tiempo sin actividad
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cerrar-Sesion|Cerrar sesión]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|Secuestro de sesión]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Validacion-En-Servidor|Validación en servidor]]
