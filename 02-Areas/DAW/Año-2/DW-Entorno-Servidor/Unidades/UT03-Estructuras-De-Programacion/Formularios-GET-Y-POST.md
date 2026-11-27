---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "Los datos llegan en $_GET (URL) o $_POST (cuerpo) con la clave del name del campo; GET para leer y buscar, POST para crear, modificar o borrar; comprobar que se envió antes de leer"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["$_GET y $_POST (PHP)"]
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

# Formularios: GET y POST

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

Los datos del usuario llegan en **`$_GET`** (en la URL) o **`$_POST`** (en el cuerpo de la petición); la clave es el **`name`** del campo, no su `id`. Apache recibe la petición y PHP rellena estas superglobales antes de la primera línea del script (se ven también dentro de las funciones). Regla: **GET para leer y buscar** (idempotente), **POST para crear, modificar o borrar**. Sin `method`, el formulario usa GET.

## Sintaxis

| | GET | POST |
|---|---|---|
| Dónde van los datos | En la URL: `form1.php?x=2&y=4` | En el cuerpo |
| Superglobal | `$_GET` | `$_POST` |
| Longitud | Limitada | Prácticamente ilimitada |
| Marcadores e historial | Sí | No |
| Uso | Búsquedas, filtros, navegación | Crear, modificar, borrar |

```php
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $nombre = trim($_POST['nombre'] ?? '');
}
```

## Ejemplo mínimo

```php
<?php
$q = trim($_GET['q'] ?? '');
?>
<form method="get">
  <input name="q" value="<?= htmlspecialchars($q) ?>">
  <button>Buscar</button>
</form>
<?php if ($q !== ''): ?><p>Buscando: <?= htmlspecialchars($q) ?></p><?php endif; ?>
```
Cómo verificarlo: la URL queda como `?q=cafe` y se puede guardar como marcador; al entrar sin `q` no sale ningún aviso.

## Errores encontrados

- **Leer `$_POST['campo']` al cargar la página por primera vez** (soluciones de clase): `Warning: Undefined array key`. Se comprueba el método o se usa `??`.
- `type="password"` solo oculta en pantalla: sin HTTPS viaja en texto plano.

## Cuándo usarlo frente a alternativas

- GET si la petición no cambia nada y se puede repetir; POST si cambia datos (y después, [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|PRG]]).

## Preguntas de repaso
¿Cuándo GET y cuándo POST en un formulario?;;GET para leer y buscar (los datos en la URL, se pueden guardar como marcador); POST para crear, modificar o borrar (en el cuerpo).
¿Con qué clave llega un campo a `$_POST`: su `id` o su `name`?;;Con su `name`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Campos-De-Formulario-En-PHP|Campos de formulario]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Validacion-En-Servidor|Validación en servidor (UT04)]]
