---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Sin cookies, el id de sesión se pasa a mano por la URL o en un campo oculto del formulario; quien vea esa URL entra en la sesión"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), presentación «Construyendo memoria en la web: gestión de estado HTTP en PHP»"
aliases: ["Sesión sin cookies (PHP)"]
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

# Sesión sin cookies

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

Hay casos en que la cookie `PHPSESSID` no sirve: el navegador o una extensión bloquean las cookies, o hay que tener **dos sesiones a la vez en el mismo navegador** (profesor en una pestaña y alumno en otra; las cookies se comparten por dominio, así que las dos pestañas tendrían la misma). Entonces el id se **propaga a mano**: en la URL de los enlaces o en un campo oculto de los formularios.

## Sintaxis

```php
<a href="siguiente.php?<?= session_name() ?>=<?= session_id() ?>">Siguiente</a>

<form action="guardar.php" method="post">
  <input type="hidden" name="<?= session_name() ?>" value="<?= session_id() ?>">
</form>
```

## Ejemplo mínimo

```php
<?php
session_start();
echo 'Id de esta sesión: ', session_id(), "\n";
echo 'Enlace: siguiente.php?', session_name(), '=', session_id(), "\n";
```

Cómo verificarlo: `session_id()` imprime el mismo valor que la cookie en DevTools.

## Errores encontrados

- **Creer que PHP reescribe solo los enlaces** (lo que dicen las diapositivas): solo con `session.use_trans_sid = 1`. Por defecto está a 0 y `session.use_only_cookies = 1`, así que PHP no lo hace y además **ignora** el id que llegue por la URL. Está desactivado por seguridad (comprobado con PHP 8.0.30 el 2026-10-27).
- **El id en la URL se ve y se comparte:** quien reciba ese enlace entra en la sesión ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|secuestro de sesión]]).

## Cuándo usarlo frente a alternativas

- **Cookie `PHPSESSID`:** siempre que se pueda; es lo normal.
- **Id en la URL o en el formulario:** solo en el caso extremo, sabiendo que es inseguro. Para dos usuarios en el mismo navegador, lo práctico es una ventana privada o un perfil distinto.

## Preguntas de repaso
¿Por qué PHP no pasa por defecto el id de sesión en la URL?;;Porque `session.use_trans_sid` está a 0 y `session.use_only_cookies` a 1: el id en la URL se filtra y permite el secuestro de sesión.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|Secuestro de sesión]]
