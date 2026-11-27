---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut02-insercion-de-codigo-en-paginas-web
estado: activo
fecha: 2026-11-21
resumen: "Enlace (GET con parámetros a mano), formulario GET (búsquedas), formulario POST (contraseñas y cambios) y header('Location: ...') en el servidor, antes de cualquier HTML y seguido de exit"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 2 Inserción de código en páginas web (RA2): presentaciones «Radiografía de la web» y «PHP: la mente del camaleón», tabla de operadores del libro, infografía de navegación, ejercicios con soluciones y restaurante"
aliases: ["Enlaces, formularios y header (PHP)"]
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

# Navegación entre páginas

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]

## Concepto

Hay tres formas de pasar de una página a otra: el **enlace** (petición GET con los parámetros escritos a mano en la URL), el **formulario** (GET o POST con los campos que rellena el usuario) y la **redirección** del servidor con `header('Location: ...')`, que responde con un 302 y obliga al navegador a hacer un GET. `header()` tiene que ejecutarse **antes de enviar cualquier HTML** y va seguido de `exit`. Para conservar datos entre páginas hace falta la sesión ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|UT05]]).

## Sintaxis

| Herramienta | Dónde | Cómo viajan los datos | Para qué |
|---|---|---|---|
| `<a href="pagina.php?param=valor">` | Cliente | GET, a mano en la URL | Navegar, marcadores |
| `<form method="get">` | Cliente | GET, el navegador añade los campos | Búsquedas, filtros |
| `<form method="post">` | Cliente | POST, en el cuerpo | Contraseñas, cambios de datos |
| `header('Location: pagina.php')` | Servidor | Respuesta 302 → GET | Redirigir tras procesar |

## Ejemplo mínimo

```php
<?php
// detalle.php
$productos = [1 => "Café", 2 => "Té"];
$id = (int) ($_GET['id'] ?? 0);
if (!isset($productos[$id])) {
    header('Location: index.php');   // antes de cualquier HTML
    exit;
}
?>
<h1><?= htmlspecialchars($productos[$id]) ?></h1>
<a href="detalle.php?id=2">Ver el té</a>
```
Cómo verificarlo: `detalle.php?id=1` muestra "Café"; `?id=99` redirige a la portada (en Network, un 302 y luego un GET).

## Errores encontrados

- `header()` después de un `echo` o de HTML: "headers already sent".
- Olvidar `exit` tras `header()`: el script sigue ejecutándose.
- Datos personales por GET: quedan en la URL, el historial y los logs.

## Cuándo usarlo frente a alternativas

- Enlace para navegar con parámetros fijos; formulario GET para buscar; POST para cambiar algo; `header()` para volver tras procesar ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|PRG]]).

## Preguntas de repaso
¿Qué hace `header('Location: index.php')` y qué condición tiene?;;Envía una redirección (302) que obliga al navegador a pedir index.php por GET. Tiene que ejecutarse antes de enviar cualquier HTML, y después va `exit;`.
¿Cuándo usar un enlace, un formulario GET y un formulario POST?;;Enlace para navegar con parámetros fijos; formulario GET para búsquedas y filtros; formulario POST para contraseñas y para cambiar datos.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/PHP-Embebido-En-HTML|PHP embebido en HTML]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG (UT04)]]
