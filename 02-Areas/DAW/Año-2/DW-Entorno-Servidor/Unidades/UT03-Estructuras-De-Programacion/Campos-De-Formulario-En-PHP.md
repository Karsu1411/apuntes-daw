---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "text y password el texto, radio el value elegido (mismo name), select el value del option, checkbox su value solo si está marcado (con name[] llega un array), textarea su contenido y submit su value si tiene name"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["Campos de formulario (PHP)"]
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

# Qué envía cada campo de formulario

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

Cada tipo de campo llega a PHP de una forma. Lo más traicionero: un **checkbox** solo llega **si está marcado** (si no, la clave no existe), y con `name="opciones[]"` llega un **array**; un `submit` con `name` permite saber **qué botón** se pulsó.

## Sintaxis

| Campo | Qué envía |
|---|---|
| `text`, `password` | El texto escrito |
| `radio` | Mismo `name` en todos; llega el `value` elegido |
| `select` | El `value` del `option` elegido |
| `checkbox` | Su `value` (o `"on"`) solo si está marcado; con `name="opciones[]"`, un array |
| `textarea` | El texto entre las etiquetas |
| `submit` | Su `value` si tiene `name`: `isset($_POST['guardar'])` |

## Ejemplo mínimo

```php
<?php
$extras = $_POST['extras'] ?? [];          // checkbox múltiple: puede no llegar
$accion = isset($_POST['borrar']) ? 'borrar' : 'guardar';
?>
<form method="post">
  <label><input type="checkbox" name="extras[]" value="leche"> Leche</label>
  <label><input type="checkbox" name="extras[]" value="azucar"> Azúcar</label>
  <button name="guardar">Guardar</button>
  <button name="borrar">Borrar</button>
</form>
<p><?= $accion ?>: <?= htmlspecialchars(implode(', ', $extras)) ?></p>
```

## Errores encontrados

- `$_POST['acepto']` de un checkbox sin marcar: la clave no existe → aviso. Se usa `isset()` o `??`.
- Un grupo de checkbox sin `[]` en el `name`: solo llega el último marcado.

## Cuándo usarlo frente a alternativas

- `radio` para elegir uno; `checkbox` con `[]` para varios; `select` para listas largas.

## Preguntas de repaso
¿Qué llega a PHP de un checkbox sin marcar y cómo se reciben varios?;;Nada: la clave no existe (se usa `isset` o `??`). Con `name="opciones[]"` los marcados llegan como array.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Formularios-GET-Y-POST|Formularios: GET y POST]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Arrays-PHP|Arrays]]
