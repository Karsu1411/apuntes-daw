---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Logout completo: vaciar $_SESSION, caducar la cookie PHPSESSID y session_destroy(); session_destroy() solo borra el archivo del servidor"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), presentación «Construyendo memoria en la web: gestión de estado HTTP en PHP»"
aliases: ["Cerrar sesión (PHP)"]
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

# Cerrar sesión

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

Cerrar sesión (*logout*) es dejar sin efecto la [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|sesión]] en los tres sitios donde existe: los datos de la petición actual (`$_SESSION`), la cookie del navegador (`PHPSESSID`) y el archivo del servidor. Las diapositivas dicen que `session_destroy()` "resetea todo el estado", pero solo hace lo último.

## Sintaxis

```php
session_start();
$_SESSION = [];                                        // 1. vacía los datos de esta petición
setcookie(session_name(), '', time() - 3600, '/');    // 2. borra la cookie PHPSESSID
session_destroy();                                     // 3. borra el archivo del servidor
header('Location: index.php');
exit;
```

El enunciado de RA2 usa `session_unset()` + `session_destroy()`: también vale, pero deja la cookie en el navegador.

El cierre por inactividad de la infografía «Sesiones y expiración» usa `session_unset()` + `session_destroy()`, igual que el enunciado de RA2: borra los datos pero deja la cookie en el navegador ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Expiracion-De-Sesion|Expiración de la sesión]]).

## Ejemplo mínimo

```php
<?php
// salir.php
session_start();
$_SESSION = [];
setcookie(session_name(), '', time() - 3600, '/');
session_destroy();
header('Location: login.php');
exit;
```

Cómo verificarlo: en DevTools → Application → Cookies, `PHPSESSID` desaparece tras salir; volver atrás y recargar una página privada lleva al login.

## Errores encontrados

- **Solo `session_destroy()`:** el resto del script sigue viendo los datos en `$_SESSION` y el navegador conserva la cookie.
- **Olvidar `session_start()` en `salir.php`:** no hay sesión que destruir y `session_destroy()` avisa.

## Cuándo usarlo frente a alternativas

- **Logout completo** al salir de una zona privada.
- **`unset($_SESSION['clave'])`** para quitar un dato concreto (un mensaje flash, el carrito) sin cerrar la sesión.

## Preguntas de repaso
Escribe un logout completo;;`$_SESSION = []; setcookie(session_name(), '', time() - 3600, '/'); session_destroy();` y redirigir con `header()` + `exit`.
¿Qué no hace `session_destroy()`?;;No vacía `$_SESSION` en el script actual ni borra la cookie `PHPSESSID` del navegador: solo borra el archivo del servidor.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-Sesiones|Autenticación con sesiones]]
