---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "session_start() carga en $_SESSION los datos que el servidor guarda para ese navegador; el navegador solo lleva el id aleatorio en la cookie PHPSESSID"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), presentación «Construyendo memoria en la web: gestión de estado HTTP en PHP» e infografía «Cookies y sesiones» (2026-11-25)"
aliases: ["Sesiones (PHP)"]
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

# Sesiones en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

Una **sesión** guarda los datos del usuario **en el servidor**. El navegador solo lleva una llave: la cookie `PHPSESSID`, con un id largo y aleatorio. En cada petición, `session_start()` usa esa llave para abrir el cajón correcto y dejar los datos en `$_SESSION`, que se lee y se escribe como un array. Lo que se escribe se guarda solo al acabar el script.

`session_start()`:

1. ¿El navegador mandó la cookie `PHPSESSID`?
2. **Sí:** busca el archivo de esa sesión y rellena `$_SESSION` con sus datos.
3. **No:** crea una sesión vacía, genera un id aleatorio y manda `Set-Cookie: PHPSESSID=...`.

## Sintaxis

```php
session_start();                                       // en cada página que use la sesión, antes de cualquier HTML
$_SESSION['pizza'] = ($_SESSION['pizza'] ?? 0) + 1;   // escribir
echo $_SESSION['pizza'];                              // leer en cualquier petición posterior
unset($_SESSION['pizza']);                            // borrar un dato
```

**Dónde se guarda:** un archivo de texto por sesión, `sess_<id>`, con los datos serializados (`pizza|i:1;usuario|s:5:"admin";`). La carpeta la marca `session.save_path`: `/var/lib/php/sessions` en Debian/Ubuntu (lo que dicen las diapositivas); en la imagen Docker del entorno está vacía y PHP usa `/tmp`.

**En XAMPP** (infografía «Cookies y sesiones», bloque 2), los archivos de sesión van en:

| Sistema | Carpeta |
|---|---|
| Windows | `C:\xampp\tmp\` |
| Linux | `/opt/lampp/temp/` |
| macOS | `/Applications/XAMPP/xamppfiles/temp/` |

Ejemplo del contenido de `/opt/lampp/temp/sess_8f4c91…`: `usuario|s:5:"admin";rol|s:13:"administrador";`.

## Ejemplo mínimo

```php
<?php
session_start();
$_SESSION['visitas'] = ($_SESSION['visitas'] ?? 0) + 1;
?>
<p>Has visto esta página <?= $_SESSION['visitas'] ?> veces.</p>
```

Cómo verificarlo: cada recarga suma 1. Abre la misma página en una ventana privada: empieza en 1 (otra cookie, otra sesión). En el entorno: `docker compose exec web cat /tmp/sess_<id>`, con el id copiado de DevTools.

## Errores encontrados

- **`session_start()` después del HTML:** "headers already sent", porque tiene que mandar la cookie en las cabeceras.
- **Usar `$_SESSION` sin `session_start()`:** a diferencia de `$_GET` y `$_POST`, no existe hasta llamarla.
- **Recorrer una clave que puede no existir** (`alumnos.php` de clase): `foreach ($_SESSION['alumnos'] ...)` la primera vez da `Undefined array key` y `foreach() argument must be of type array|object, null given` en PHP 8. Se recorre `$_SESSION['alumnos'] ?? []`.

## Cuándo usarlo frente a alternativas

- **Sesión frente a [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|cookie]]:** todo lo que decida permisos o tenga valor (usuario, rol, carrito) va en la sesión; en la cookie, solo preferencias que no importe que el usuario cambie.
- **Sesión frente a base de datos:** la sesión es memoria de la visita; lo que tenga que durar (pedidos, usuarios) va a la base de datos ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04]]).
- Las diapositivas la llaman "totalmente segura": los datos sí están en el servidor, pero quien robe el id entra ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|secuestro de sesión]]).
- **Coste:** la sesión ocupa recursos del servidor y PHP bloquea su archivo mientras dura cada petición; por la red solo viaja el id (la cookie manda todos sus datos en cada petición).
- **Cuándo caduca:** no a los 24 minutos exactos; ver [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Expiracion-De-Sesion|Expiración de la sesión]].

## Preguntas de repaso
¿Qué hace `session_start()`?;;Si el navegador manda `PHPSESSID`, carga esa sesión en `$_SESSION`; si no, crea una nueva con un id aleatorio y lo envía en una cookie.
¿Qué viaja al navegador en una sesión de PHP y dónde están los datos?;;Solo la cookie `PHPSESSID` con el id; los datos están en el servidor, en un archivo `sess_<id>` (carpeta de `session.save_path`).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|Cookies]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Expiracion-De-Sesion|Expiración de la sesión]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cerrar-Sesion|Cerrar sesión]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-Sesiones|Autenticación con sesiones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]] y [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Mensajes-Flash|mensajes flash]]: los dos se apoyan en la sesión
