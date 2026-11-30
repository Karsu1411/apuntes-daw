---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Par clave-valor que el servidor manda con setcookie() y el navegador devuelve en cada petición; vive en el cliente, así que solo vale para lo que no importe que el usuario cambie"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), presentación «Construyendo memoria en la web: gestión de estado HTTP en PHP» e infografía «Cookies y sesiones» (2026-11-25)"
aliases: ["Cookies (PHP)"]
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

# Cookies

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

Una **cookie** es un par clave-valor que genera el servidor y guarda el navegador. El servidor la manda en la cabecera `Set-Cookie` de una respuesta, y el navegador la devuelve sola en la cabecera `Cookie` de cada petición siguiente a ese dominio. Vive en el cliente: el usuario la ve en texto plano y la puede borrar o cambiar.

```text
GET /index.php                      → petición limpia
200 OK + Set-Cookie: zap=42; Expires=...
GET /perfil.php + Cookie: zap=42    → el navegador la devuelve sola
```

## Sintaxis

```php
setcookie('tema', 'oscuro', time() + 30 * 24 * 3600);  // escribir: antes de cualquier salida
echo $_COOKIE['tema'] ?? 'claro';                       // leer: llega en la petición SIGUIENTE
setcookie('tema', '', time() - 3600);                   // borrar: caducidad en el pasado
```

- Sin caducidad (tercer argumento) es una **cookie de sesión**: muere al cerrar el navegador.
- Cada navegador las separa por dominio.
- `$_COOKIE` es una superglobal: está en todo el script.

**Atributos** (infografía «Cookies y sesiones», bloques 5, 6 y 9). Con un array de opciones (PHP 7.3 o más) se ponen todos a la vez:

| Atributo | Para qué |
|---|---|
| `expires` / Max-Age | Fecha o duración; sin él, cookie de sesión |
| `path` | Ruta de la aplicación en la que se envía |
| `domain` | Dominio al que se aplica |
| `secure` | Solo se envía por HTTPS |
| `samesite` | Restringe el envío desde otros sitios (`Lax`: no va en los POST que vienen de fuera) |
| `httponly` | JavaScript no puede leerla (`document.cookie`): un XSS no la roba |

```php
setcookie('recordar_email', $email, [
    'expires'  => time() + 30 * 24 * 3600,
    'httponly' => true,
    'samesite' => 'Lax',
]);
```

Desde JavaScript (en el cliente) también se crean, pero sin `HttpOnly`: `document.cookie = "idioma=es; max-age=3600; path=/";`

## Ejemplo mínimo

```php
<?php
if (!isset($_COOKIE['primera'])) {
    setcookie('primera', date('d/m/Y H:i'), time() + 3600);
    echo 'Primera visita.';
} else {
    echo 'Volviste. Primera visita: ' . htmlspecialchars($_COOKIE['primera']);
}
```

Cómo verificarlo: la primera carga dice "Primera visita"; la segunda, la fecha. En DevTools → Application → Cookies aparece `primera`; bórrala y vuelve a empezar.

## Errores encontrados

- **Leer `$_COOKIE` en la misma petición del `setcookie()`:** todavía no está; `setcookie()` solo añade la cabecera a la respuesta.
- **`setcookie()` después de un `echo` o de HTML:** "headers already sent". Va antes de cualquier salida.
- **Guardar en una cookie algo que decide permisos** (`admin=true`, el rol, el precio, el carrito): el usuario lo cambia desde DevTools en dos clics. Eso va en la [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|sesión]].
- **Usar el valor sin validar ni escapar:** viene del cliente como cualquier dato de formulario.

## Cuándo usarlo frente a alternativas

| Criterio | Cookies | [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP\|Sesiones]] |
|---|---|---|
| Dónde | Navegador | Servidor (archivos o base de datos) |
| Manipulación | El usuario la lee y la cambia | El usuario solo tiene el id |
| Capacidad | Unos 4 KB de texto | Lo que quepa en el disco; admite arrays |
| Uso | Preferencias de interfaz, "recordar idioma" | Autenticación, carritos, datos críticos |

**Qué guardar en cada sitio** (la misma infografía, bloques 11 y 13):

| Información | Dónde |
|---|---|
| Idioma, tema claro u oscuro, preferencias visuales, aceptación de cookies | Cookie |
| Usuario autenticado, permisos y roles, datos temporales de un formulario, token CSRF | Sesión |
| Carrito de la compra | Sesión o base de datos |
| Recordar el inicio de sesión | Cookie con un token seguro que se valida en el servidor (nunca el usuario o el rol) |

En resumen: en una **cookie**, lo pequeño y persistente cuya modificación no comprometa la aplicación; en la **sesión**, lo que debe controlar el servidor; en la **base de datos**, lo que tiene que durar independientemente del navegador. Ventajas de la cookie que cita la infografía: dura días o meses, no gasta recursos del servidor ni bloquea el archivo de sesión y no hace falta `session_start()`.

## Preguntas de repaso
Escribe una cookie `tema` con valor `oscuro` que dure 30 días, y bórrala después;;`setcookie('tema', 'oscuro', time() + 30 * 24 * 3600);` y para borrar `setcookie('tema', '', time() - 3600);`
¿Por qué `$_COOKIE` no tiene la cookie en la misma petición del `setcookie()`?;;Porque `setcookie()` solo añade la cabecera a la respuesta; el navegador la devuelve en la petición siguiente.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/HTTP-Sin-Estado|HTTP sin estado]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]]: la sesión también usa una cookie, `PHPSESSID`
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida]]
- Infografía «Cookies y sesiones» (fuente)
