---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "fetch() da la siguiente fila (false al acabar), fetchAll() todas en un array y un PDOStatement se recorre con foreach; FETCH_ASSOC da arrays asociativos y hay que tratar el caso sin registros"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación PDO e infografía PDO"
aliases: ["fetch y fetchAll (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/base-de-datos, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Recuperar resultados

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

Tras ejecutar un `SELECT`, las filas se recogen del `PDOStatement`. Cada fila es un array (asociativo con `FETCH_ASSOC`). Las vistas tienen que tratar siempre el caso de **cero filas** ("No hay productos").

## Sintaxis

| Método | Devuelve | Cuándo |
|---|---|---|
| `$stmt->fetch(PDO::FETCH_ASSOC)` | Una fila, o `false` si no quedan | Recorrer uno a uno, o consulta por id (una fila) |
| `$stmt->fetchAll(PDO::FETCH_ASSOC)` | Array con todas las filas (vacío si no hay) | Trabajar con todos a la vez, pasarlos a la vista |
| `foreach ($stmt as $fila)` | Recorre el `PDOStatement` (implementa `Traversable`) | Pintar directamente |
| `$stmt->fetchColumn()` | El valor de la primera columna | `COUNT(*)`, `SUM(...)` |

`FETCH_ASSOC`: `['nombre' => 'Raton']`; `FETCH_NUM`: `[0 => 'Raton']`; `FETCH_BOTH` (por defecto si no se configura): las dos. `$bd->lastInsertId()` da el id generado por `AUTO_INCREMENT` tras un `INSERT`.

## Ejemplo mínimo

```php
<?php
require_once 'pdo.php';
$bd = conectar();

$stmt = $bd->prepare('SELECT nombre, precio FROM producto WHERE codigo = ?');
$stmt->execute(['PR9']);
$producto = $stmt->fetch();            // false: no existe
echo $producto ? $producto['nombre'] : 'No existe ese producto', "\n";

$productos = $bd->query('SELECT nombre, precio FROM producto WHERE precio > 1000')->fetchAll();
if (!$productos) {
    echo "No hay productos\n";         // array vacío
}
foreach ($bd->query('SELECT nombre FROM producto') as $fila) {
    echo $fila['nombre'], "\n";
}
```

## Errores encontrados

- Usar `$fila['nombre']` sin comprobar que `fetch()` no devolvió `false`: aviso "Trying to access array offset on value of type bool".
- `while ($fila = $stmt->fetch())` con `fetchAll()` hecho antes: el cursor ya está al final y no sale nada.
- Usar `rowCount()` para saber cuántas filas devuelve un `SELECT` (lo hace la solución del aula de la tienda): con MySQL suele funcionar, pero PHP no lo garantiza en todos los motores; mejor `count($stmt->fetchAll())` o un `COUNT(*)`.
- Sin `FETCH_ASSOC` (ni por defecto en la conexión), cada valor sale dos veces (por nombre y por posición) en `print_r`.

## Cuándo usarlo frente a alternativas

- **`fetch` frente a `fetchAll`:** `fetch` para una fila (consulta por id) o resultados enormes; `fetchAll` para pasar el listado a la vista y saber si está vacío.

## Preguntas de repaso
¿Qué devuelve `fetch()` cuando no quedan filas?;;`false`.
Bucle que recorre el resultado de una consulta fila a fila como array asociativo
?
```php
while ($fila = $stmt->fetch(PDO::FETCH_ASSOC)) { ... }
```

¿Cómo se obtiene el id generado por `AUTO_INCREMENT` tras un INSERT?;;`$bd->lastInsertId()`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Query-Exec-Y-Prepare|query, exec y prepare]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida]]: al pintar las filas
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Consultas-Con-Varias-Tablas|Consultas con varias tablas]]
