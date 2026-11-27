---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Tras procesar un POST, el servidor redirige con header('Location: ...') y exit a una página GET; así recargar no repite el envío ni duplica la inserción"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), infografía «Patrón POST/Redirect/GET en PHP», ejemplo «gestion_alumnos» y presentación «Arquitectura CRUD»"
aliases: ["Post-Redirect-Get (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Patrón PRG (Post/Redirect/Get)

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

Si una página que ha procesado un POST se queda en pantalla, **recargar** la vuelve a enviar (el navegador avisa de "reenviar el formulario") y la inserción se duplica. El **patrón PRG** lo evita: el servidor procesa el POST, responde con una **redirección** (`Location`) y el navegador hace un **GET** a la página de resultado. Recargar repite ese GET, que no cambia nada.

*[imagen no publicada]*

## Sintaxis

```php
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // 1. validar y ejecutar el SQL
    // 2. (opcional) guardar un mensaje flash en $_SESSION
    header('Location: productos.php');   // 302 por defecto
    exit;                                // 3. cortar el script aquí
}
// 4. a partir de aquí, la página GET
```

`header('Location: productos.php', true, 303)` responde **303 See Other** (lo que usa la solución CRUD del aula), pensado exactamente para "después de un POST, ve con GET a otra URL".

## Ejemplo mínimo

```php
<?php
// alumnos.php (ejemplo "gestion_alumnos" del aula, con escape)
session_start();
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['nombre'])) {
    $_SESSION['alumnos'][] = $_POST['nombre'];
    header('Location: alumnos.php');
    exit;
}
?>
<ul>
<?php foreach ($_SESSION['alumnos'] ?? [] as $nombre): ?>
  <li><?= htmlspecialchars($nombre) ?></li>
<?php endforeach; ?>
</ul>
```

Cómo verificarlo: añade un alumno y pulsa F5: no aparece repetido ni sale el aviso de reenvío.

## Errores encontrados

- `Cannot modify header information - headers already sent`: hubo salida (un `echo`, un `var_dump`, HTML o un espacio antes de `<?php`) antes de `header()`. El procesamiento del POST va antes de cualquier HTML.
- Olvidar `exit;` tras `header('Location: ...')`: el script sigue ejecutándose (y puede hacer más cosas).
- `print_r($e)` antes de `header()` en el `catch` (solución CRUD del aula): rompe la redirección.
- `foreach ($_SESSION['alumnos'] ...)` sin `?? []` la primera vez: aviso porque la clave no existe.

## Cuándo usarlo frente a alternativas

- **302 frente a 303:** los dos funcionan en los navegadores; 303 dice explícitamente "sigue con GET". 301 no se usa aquí: es permanente y se guarda en caché.
- **PRG frente a mostrar el resultado en la misma respuesta del POST:** solo si el POST no cambia nada (un buscador puede ir por GET directamente).

## Preguntas de repaso
Patrón PRG;;;Post-Redirect-Get: tras procesar un POST se redirige (302 o 303) a una página GET, para que recargar no repita el envío.
¿Qué pasa si haces `echo` antes de `header('Location: ...')`?;;Error "headers already sent": la redirección falla porque las cabeceras ya se enviaron.
¿Por qué va `exit;` después de `header('Location: ...')`?;;Porque `header()` no para el script: sin `exit` sigue ejecutándose lo que hay debajo.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Mensajes-Flash|Mensajes flash]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/CRUD-Modular|CRUD modular]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05]]: sesiones y estado
