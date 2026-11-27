---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "function nombre($param, $opcional = valor) { return ...; } evita repetir código (DRY); tipos en parámetros y retorno; las nativas se consultan en el manual; function_exists para versiones antiguas"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["Funciones (PHP)"]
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

# Funciones en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

Una **función** agrupa código con nombre para no repetirlo (**DRY**). Se declara con `function`, recibe **parámetros** (los opcionales llevan un valor por defecto) y devuelve un resultado con `return`. PHP 7/8 admite **tipos** en parámetros y retorno. El nombre va sin `$`, empieza por letra o `_` y **no distingue mayúsculas** (las variables sí). Las funciones nativas (`strlen`, `strtoupper`, `str_repeat`...) no se memorizan: se consultan en el manual de PHP. `function_exists()` permite dar una alternativa si el servidor es antiguo.

## Sintaxis

```php
function saludar(string $nombre, string $idioma = 'es'): string {
    return $idioma === 'fr' ? "Bonjour $nombre" : "Hola $nombre";
}
echo saludar('Glenn');         // Hola Glenn
echo saludar('Glenn', 'fr');   // Bonjour Glenn
```

## Ejemplo mínimo

```php
<?php
function precio_con_iva(float $base, float $iva = 0.21): float {
    return round($base * (1 + $iva), 2);
}
echo precio_con_iva(10), " ", precio_con_iva(10, 0.10), "\n";
```
Salida: `12.1 11`.

## Errores encontrados

- Usar dentro de la función una variable de fuera sin pasarla: no existe ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Ambito-Y-Referencias-PHP|ámbito]]).
- Hacer `echo` dentro de la función en vez de `return`: no se puede reutilizar el resultado.

## Cuándo usarlo frente a alternativas

- Una función por regla de negocio o por operación que se repite; las de datos, en la capa de datos (UT04).

## Preguntas de repaso
¿Cómo se declara un parámetro opcional en una función de PHP?;;Dándole un valor por defecto: `function saludar($nombre, $idioma = 'es')`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Ambito-Y-Referencias-PHP|Ámbito y referencias]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Include-Y-Require|include y require]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Reglas-De-Negocio|Reglas de negocio]]
