---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Quien consigue el id de sesión entra como el usuario; se protege con HTTPS, cookie HttpOnly y Secure, y session_regenerate_id(true) tras el login"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), presentación «Construyendo memoria en la web», diapositiva 14 (session hijacking); las defensas son elaboración propia sobre la documentación de PHP"
aliases: ["Secuestro de sesión (PHP)"]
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

# Secuestro de sesión

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

El **secuestro de sesión** (*session hijacking*) es entrar como otro usuario usando su id de sesión. La sesión guarda los datos en el servidor, pero la llave (`PHPSESSID`) va y viene por la red: quien la consiga (de una URL con el id, de una red sin HTTPS o con un script inyectado que lea `document.cookie`) es ese usuario para el servidor. Una variante es la **fijación** (*session fixation*): el atacante hace que la víctima use un id que él ya conoce y espera a que inicie sesión.

> [!note] Ampliado
> Las diapositivas solo nombran el riesgo de pasar el id por la URL. La configuración segura (`httponly`, `secure`, `samesite`, `use_strict_mode`, `use_only_cookies`) está en la infografía «Cookies y sesiones» y en la infografía «Sesiones y expiración» (noviembre). Sigue siendo elaboración propia `session_regenerate_id(true)`.

## Sintaxis

```php
session_set_cookie_params([
    'httponly' => true,     // JavaScript no puede leer la cookie
    'secure'   => true,     // solo viaja por HTTPS
    'samesite' => 'Lax',    // no se manda desde otros sitios en peticiones POST
]);
session_start();

// justo después de validar usuario y contraseña:
session_regenerate_id(true);   // id nuevo; true borra el archivo del anterior
```

**La misma configuración en `php.ini`** (en XAMPP para Linux, `/opt/lampp/etc/php.ini`), como la recomiendan las infografías:

```ini
session.use_strict_mode = 1     ; rechaza ids de sesión que no ha creado el servidor
session.use_only_cookies = 1    ; el id nunca viaja en la URL
session.cookie_httponly = 1
session.cookie_secure = 0       ; en localhost; 1 en producción (HTTPS)
session.cookie_samesite = Lax
```

Sin tocar `php.ini` (por ejemplo, en el XAMPP de clase), se ponen con `ini_set('session.use_strict_mode', '1');` y los demás antes de `session_start()`, como en la entrega del RA4. La infografía «Cookies y sesiones» pone `cookie_secure = 1`; en `http://localhost` eso hace que la cookie no se envíe y la sesión se pierda en cada petición, así que en local va a 0, como dice la de expiración.

## Ejemplo mínimo

```php
<?php
session_start();
$antes = session_id();
session_regenerate_id(true);
echo $antes === session_id() ? 'mismo id' : 'id nuevo';
```

Cómo verificarlo: imprime "id nuevo"; en DevTools, el valor de `PHPSESSID` cambia.

## Errores encontrados

- **No regenerar el id al hacer login:** un id fijado o robado antes del login sigue valiendo después.
- **`secure` en local sin HTTPS:** la cookie no se envía y la sesión "se pierde" en cada petición. En `http://localhost`, sin `secure`.
- En la configuración del entorno, `session.cookie_httponly` está desactivado: hay que activarlo a mano.

## Cuándo usarlo frente a alternativas

- `session_regenerate_id(true)`: siempre tras un login correcto (y al cambiar de privilegios).
- `httponly` siempre; `secure` siempre que la web vaya por HTTPS (en producción, siempre).

## Preguntas de repaso
¿Para qué sirve `session_regenerate_id(true)` y cuándo se llama?;;Para cambiar el id de sesión y borrar el anterior; justo después de un login correcto, para que un id robado o fijado antes no sirva.
¿Qué tres opciones de la cookie de sesión protegen contra el secuestro?;;`httponly` (JavaScript no la lee), `secure` (solo por HTTPS) y `samesite` (no se manda desde otros sitios).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesion-Sin-Cookies|Sesión sin cookies]]: el id en la URL
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-Sesiones|Autenticación con sesiones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida]]: sin XSS no hay script que robe la cookie
