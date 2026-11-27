---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Par clave-valor que el servidor manda con setcookie() y el navegador devuelve en cada petición; vive en el cliente, así que solo vale para lo que no importe que el usuario cambie"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), presentación «Construyendo memoria en la web: gestión de estado HTTP en PHP»"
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

## Preguntas de repaso
Escribe una cookie `tema` con valor `oscuro` que dure 30 días, y bórrala después;;`setcookie('tema', 'oscuro', time() + 30 * 24 * 3600);` y para borrar `setcookie('tema', '', time() - 3600);`
¿Por qué `$_COOKIE` no tiene la cookie en la misma petición del `setcookie()`?;;Porque `setcookie()` solo añade la cabecera a la respuesta; el navegador la devuelve en la petición siguiente.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/HTTP-Sin-Estado|HTTP sin estado]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]]: la sesión también usa una cookie, `PHPSESSID`
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida]]
