---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-29
resumen: "La sesión no se cierra sola: gc_maxlifetime solo deja que el recolector borre los datos y cookie_lifetime controla la cookie; el cierre por inactividad se programa con una marca de tiempo en $_SESSION"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), infografía «Sesiones en PHP: ¿Cuándo expiran y cómo consultarlo?» (2026-11-26)"
aliases: ["Expiración de la sesión (PHP)", "Caducidad por inactividad (PHP)"]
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

# Expiración de la sesión

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

Una [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|sesión]] **no caduca sola a los 24 minutos**. Hay dos parámetros de `php.ini` y ninguno cierra la sesión del usuario:

| Parámetro | Qué controla | Por defecto |
|---|---|---|
| `session.gc_maxlifetime` | Cuánto tiempo pueden quedar los **datos** en el servidor antes de que el recolector de basura **pueda** borrarlos (lo hace cuando le toca, no en el segundo exacto) | `1440` (24 min) |
| `session.cookie_lifetime` | Cuánto conserva el **navegador** la cookie de sesión: `0` = hasta cerrar el navegador; un número = segundos fijos | `0` |

Para que alguien tenga que volver a entrar tras un tiempo sin actividad, hay que programarlo: guardar en `$_SESSION` la hora de la última petición y, en cada página, comprobar cuánto ha pasado. Fuente: infografía «Sesiones y expiración».

## Sintaxis

```php
// consultar los valores
echo ini_get('session.gc_maxlifetime');    // 1440
echo ini_get('session.cookie_lifetime');   // 0

// cierre por inactividad (antes de pintar nada, en cada página con sesión)
session_start();
$tiempoMaximo = 1200;                       // 20 minutos
if (isset($_SESSION['ultimaActividad']) && time() - $_SESSION['ultimaActividad'] > $tiempoMaximo) {
    session_unset();
    session_destroy();
    header('Location: login.php');
    exit;
}
$_SESSION['ultimaActividad'] = time();      // si no ha caducado, se actualiza
```

`time()` da los segundos desde 1970: restando dos marcas se obtiene cuántos segundos han pasado.

## Ejemplo mínimo

```php
<?php
echo "Tiempo de vida de los datos: ", ini_get('session.gc_maxlifetime'), "\n";
echo "Duración de la cookie: ", ini_get('session.cookie_lifetime'), "\n";
```

Salida con el PHP 8.0 del entorno (comprobado el 2026-11-29):

```text
Tiempo de vida de los datos: 1440
Duración de la cookie: 0
```

Cómo verificar el cierre por inactividad sin esperar 20 minutos: entrar, buscar el archivo de la sesión (`docker compose exec web cat /tmp/sess_<id>`, con el id copiado de DevTools), cambiar a mano el número de `ultimaActividad|i:…` por uno 1300 segundos menor y recargar: la página lleva al login. Así se probó en la entrega del RA4.

## Errores encontrados

- **Creer que `gc_maxlifetime` cierra la sesión a los 24 minutos:** solo permite que el recolector borre los datos; mientras no pase, la sesión sigue viva.
- **Actualizar `ultimaActividad` antes de comprobarla:** la resta siempre da 0 y nunca caduca. Primero se comprueba y después se actualiza.
- **Comprobar la inactividad también a los visitantes sin identificar:** se les borra la sesión (y sus mensajes flash) sin motivo. En la entrega del RA4 la comprobación solo se hace si hay `cliente_id` en la sesión.
- **Destruir la sesión sin borrar la cookie:** la infografía usa `session_unset()` + `session_destroy()`; la cookie se queda en el navegador con un id que ya no vale. El cierre completo está en [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cerrar-Sesion|Cerrar sesión]].

## Cuándo usarlo frente a alternativas

- **Inactividad en el código** (`ultimaActividad`): siempre que haya login. Es lo que recomienda la infografía, combinado con la configuración segura de [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|Secuestro de sesión]].
- **`session.cookie_lifetime` > 0:** para una duración fija desde que se entra, haya actividad o no (no sirve para "20 minutos sin hacer nada").
- **Subir `gc_maxlifetime`:** solo si las sesiones tienen que durar más de 24 minutos sin peticiones; no sirve para cerrarlas.

## Preguntas de repaso
¿Por qué una sesión de PHP no se cierra exactamente a los 24 minutos de `session.gc_maxlifetime`?;;Porque ese valor solo dice cuándo puede borrar los datos el recolector de basura, y lo hace cuando le toca; para cerrar por inactividad hay que comprobarlo en el código.
Escribe la comprobación de 20 minutos de inactividad con `$_SESSION['ultimaActividad']`
?
```php
if (isset($_SESSION['ultimaActividad']) && time() - $_SESSION['ultimaActividad'] > 1200) {
    session_unset(); session_destroy();
    header('Location: login.php'); exit;
}
$_SESSION['ultimaActividad'] = time();
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cerrar-Sesion|Cerrar sesión]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|Secuestro de sesión]]: la configuración segura que la acompaña
- Infografía «Sesiones y expiración» (fuente)
