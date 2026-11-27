---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Todo dato dinámico que se pinta en HTML pasa por htmlspecialchars() para evitar XSS: entra crudo en la base de datos y sale filtrado; en atributos, además, entre comillas"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación PDO y enunciado de RA6 (fase 5)"
aliases: ["htmlspecialchars (PHP)"]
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

# Escapar la salida (htmlspecialchars)

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

Si un dato que escribió un usuario se pinta tal cual en HTML, puede llevar etiquetas o `<script>` que el navegador ejecuta (**XSS**, *cross-site scripting*). Por eso **lo que sale hacia el HTML se escapa** con `htmlspecialchars()`, que convierte `< > & " '` en entidades. En la base de datos se guarda crudo: **entra crudo, sale filtrado**.

## Sintaxis

```php
<?= htmlspecialchars($fila['nombre']) ?>
<input name="nombre" value="<?= htmlspecialchars($datos['nombre']) ?>">   <!-- atributo entre comillas -->
```

| Carácter | Sale como |
|---|---|
| `<` · `>` | `&lt;` · `&gt;` |
| `&` | `&amp;` |
| `"` · `'` | `&quot;` · `&#039;` (desde PHP 8.1 por defecto) |

## Ejemplo mínimo

```php
<?php
$nombre = '<script>alert("hola")</script>';      // como si viniera de la BD
echo '<p>' . $nombre . "</p>\n";                  // el navegador ejecutaría el script
echo '<p>' . htmlspecialchars($nombre) . "</p>\n"; // <p>&lt;script&gt;alert(&quot;hola&quot;)&lt;/script&gt;</p>
```

## Errores encontrados

- Pintar campos de la BD sin escapar (las soluciones del aula lo hacen en la tabla de productos): basta un producto llamado `<b>` para romper la página.
- Atributos sin comillas (`value=<?php echo $datos['nombre'] ?>`, como en el `update_producto.php` del aula): con un espacio en el valor, solo llega la primera palabra al formulario; con comillas y `htmlspecialchars()`, el valor entero.
- Escapar al guardar en lugar de al pintar: la BD acaba con `&lt;` y se escapa dos veces al mostrarlo.
- Pintar `$_GET` directamente (`<h3>Codigo=<?php echo $_GET['codigo'] ?></h3>`): XSS con solo modificar la URL.

## Cuándo usarlo frente a alternativas

- **`htmlspecialchars` frente a `htmlentities`:** `htmlspecialchars` escapa lo necesario sin tocar tildes ni ñ; `htmlentities` (la que citan las diapositivas) convierte además todos los caracteres con entidad. Las dos protegen.
- **Escapar la salida frente a validar la entrada:** son cosas distintas; se hacen las dos ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Validacion-En-Servidor|validación en servidor]]).

## Preguntas de repaso
¿Qué función se aplica a los datos de la BD al pintarlos en HTML, y para qué?;;`htmlspecialchars()`, para evitar XSS. Se aplica al sacarlos, no al guardarlos.
¿Qué caracteres convierte `htmlspecialchars()`?;;`<`, `>`, `&`, `"` y `'`, en entidades HTML.
¿Por qué un `value` de un formulario de edición va entre comillas y escapado?;;Sin comillas, un espacio corta el valor; sin escapar, unas comillas en el dato rompen el atributo o permiten XSS.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Inyeccion-SQL|Inyección SQL]]: la defensa de la entrada hacia el SQL
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/CRUD-Modular|CRUD modular]]: el formulario de edición
