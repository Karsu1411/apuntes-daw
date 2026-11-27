---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "include avisa si falta el archivo y sigue; require da error fatal; require_once además no lo carga dos veces; una página se monta con require 'cabecera.php' y similares"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["require_once (PHP)"]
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

# include y require

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

Para repartir el código en archivos: `include` carga otro archivo y, si falta, **avisa y sigue**; `require` da **error fatal** y para; `require_once` (e `include_once`) además **no lo carga dos veces** (evita redefinir funciones). Una página se monta con `require 'cabecera.php'`, el contenido y `require 'pie.php'`; las funciones y la conexión, con `require_once`.

## Sintaxis

```php
require_once __DIR__ . '/funciones.php';   // funciones y configuración
require __DIR__ . '/cabecera.php';         // trozo de página
```

## Ejemplo mínimo

Estructura: `funciones.php` (con `function saludar...`), `cabecera.php` (el `<header>`) e `index.php`:

```php
<?php
require_once __DIR__ . '/funciones.php';
require __DIR__ . '/cabecera.php';
echo saludar('Ana');
```
Cómo verificarlo: renombra `cabecera.php`: con `require` la página se para con un error fatal; con `include`, avisa y sigue sin cabecera.

## Errores encontrados

- Rutas relativas sin `__DIR__`: dependen de desde dónde se ejecute el script.
- `require` de un archivo con funciones dos veces → `Cannot redeclare function`; para eso, `require_once`.

## Cuándo usarlo frente a alternativas

- `require_once` para lo imprescindible (funciones, conexión); `include` para trozos opcionales.

## Preguntas de repaso
Diferencia entre `include`, `require` y `require_once`;;`include` avisa y sigue si falta; `require` da error fatal; `require_once` además no carga el archivo dos veces.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Funciones-PHP|Funciones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Capa-De-Acceso-A-Datos|Capa de acceso a datos (UT04)]]
