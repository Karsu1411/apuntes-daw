---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Mensaje que se guarda en $_SESSION antes de redirigir, se muestra en la página siguiente y se borra al mostrarlo para que no reaparezca al recargar"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación «Arquitectura CRUD»"
aliases: ["Mensaje flash en sesión (PHP)"]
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

# Mensajes flash

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

Con [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|PRG]] la página de resultado es otra petición, así que el "Producto añadido" no se puede pintar directamente. Se guarda en la **sesión** antes de redirigir, la página siguiente lo **muestra y lo borra** (`unset`). Así aparece una sola vez, aunque se recargue.

## Sintaxis

```php
// En el controlador, antes de redirigir
$_SESSION['flash'] = 'Producto añadido.';
header('Location: productos.php');
exit;

// En la página de destino
$flash = $_SESSION['flash'] ?? '';
unset($_SESSION['flash']);
if ($flash) echo '<p>' . htmlspecialchars($flash) . '</p>';
```

Las dos páginas necesitan `session_start()` antes de cualquier salida.

## Ejemplo mínimo

```php
<?php
session_start();
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $_SESSION['flash'] = 'Guardado a las ' . date('H:i:s');
    header('Location: ' . $_SERVER['PHP_SELF']);
    exit;
}
$flash = $_SESSION['flash'] ?? '';
unset($_SESSION['flash']);
?>
<?php if ($flash): ?><p><?= htmlspecialchars($flash) ?></p><?php endif; ?>
<form method="post"><button>Guardar</button></form>
```

Cómo verificarlo: pulsa "Guardar" (sale el mensaje) y después F5: el mensaje desaparece.

## Errores encontrados

- Olvidar el `unset`: el mensaje se repite en cada visita.
- `session_start()` después de pintar HTML: "headers already sent" (la sesión usa una cookie).
- Pasar el mensaje por la URL (`?ok=1`): se queda en el historial y reaparece al volver.

## Cuándo usarlo frente a alternativas

- **Flash en sesión frente a parámetro en la URL:** la sesión no deja rastro en la URL y se borra sola al mostrarse; la URL vale para códigos de error simples (como el `?error=1` del aula), pero reaparecen al recargar.

## Preguntas de repaso
Mensaje flash;;;Mensaje que se guarda en `$_SESSION` antes de redirigir, se muestra en la página siguiente y se borra al mostrarlo.
¿Qué falta si un mensaje flash aparece en cada recarga?;;El `unset($_SESSION['flash'])` después de leerlo.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05]]: sesiones
