---
tipo: moc
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-10-27
resumen: "RA6: índice de la UT04, acceso a datos desde PHP con PDO (conexión, excepciones, sentencias preparadas, transacciones, CRUD con PRG), con una nota por concepto, ejercicios que los mezclan y la entrega del RA6"
autoria: ia
revisado_ia: 
tags: []
cssclasses: [karsu, karsu-tipo-moc]
---

> [!info]- Guía: MOC
> Índice de un proyecto, área o subárea. Siempre **_MOC.md** en la raíz de su carpeta.
> Lista a mano los enlaces principales: son los que cuentan para el grafo.
> Las consultas de abajo se rellenan solas.
> **resumen:** qué es este ámbito, en una línea.
> Un MOC principal (raíz de un proyecto o área) sale sin línea Parte de.

# UT04 — Acceso a datos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/_MOC|Unidades]]

## Descripción

La U.T. 4 cubre el **RA6 completo** (acceso a almacenes de datos): conectar PHP con MySQL/MariaDB mediante **PDO**, con errores como excepciones, sentencias preparadas contra la inyección SQL, recuperación de resultados, transacciones y un CRUD modular con PRG y mensajes flash. El RA6 se evalúa al 50 % con la práctica (capa de datos, enunciado) y al 50 % con una prueba escrita.

Fuentes, por orden de prioridad: las diapositivas y la infografía del profesor, sus soluciones (con los errores anotados en cada concepto) y el enunciado del RA6. El libro de Ganzábal queda como consulta: su código tiene errores de OCR.

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo ejecutable, errores, cuándo usarlo y tarjetas (`flashcards/dwes`).

## Estado actual

Convertida al formato por concepto el 2026-11-20 (antes, una sola nota `formato/clase` del 2026-10-27): 16 notas de concepto con sus tarjetas.

## Enlaces clave

- Enunciado de la parte práctica del RA6

**PDO y conexión**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/PDO|PDO]] (con la infografía del aula)
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Conexion-PDO|Conexión PDO]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Modos-De-Error-PDO|Modos de error de PDO]]

**Consultas seguras**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Inyeccion-SQL|Inyección SQL]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Sentencias-Preparadas|Sentencias preparadas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Query-Exec-Y-Prepare|query, exec y prepare]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Recuperar-Resultados|Recuperar resultados]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida (htmlspecialchars)]]

**Operaciones de negocio**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Consultas-Con-Varias-Tablas|Consultas con varias tablas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Transacciones-PDO|Transacciones con PDO]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Integridad-Referencial|Integridad referencial y errores de clave]]

**Aplicación en tres capas**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Capa-De-Acceso-A-Datos|Capa de acceso a datos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Validacion-En-Servidor|Validación en servidor]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/CRUD-Modular|CRUD modular]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]] (con la infografía del aula)
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Mensajes-Flash|Mensajes flash]]

## En mi entorno

- En clase: XAMPP (`/opt/lampp`), MySQL en `localhost`, logs en el `php_error.log` de XAMPP (las diapositivas usan rutas de MAMP). Las soluciones del aula son proyectos de Eclipse (`.project`, `.settings/`: solo configuración del IDE).
- En el portátil: Docker en `~/dev/daw/entorno-servidor` (PHP 8.0 + Apache, MariaDB 10.4, phpMyAdmin). El host de la BD es `db`, no `localhost`; la función `conectar()` de `htdocs/config.php` lo resuelve sola y funciona igual en XAMPP.
- Los usuarios de MariaDB se crean con `@'%'`, no con `@localhost` (si no, "Access denied").
- Bases de datos de prueba: `sql/tienda.sql` del entorno (tabla `producto` con id numérico) para los ejercicios 1 a 3; `tienda_online` del aula (tienda.sql) para el 4 y los ejemplos de los conceptos.
- Ejercicios en `htdocs/ejercicios/ut04-acceso-a-datos/`; logs en vivo con `docker compose logs -f web`.
- Cómo lo aplico en el RA6: un `pdo.php` con la conexión y `ERRMODE_EXCEPTION`, funciones de acceso a datos que usen siempre `prepare`, `try/catch` con `error_log()` y mensaje genérico, y altas, bajas y cambios por POST con PRG.

## Ejercicios

Cada ejercicio mezcla varios conceptos. Antes: `docker compose up -d` y crear la BD (ver el README de `~/dev/daw/entorno-servidor`). Al menos 10 minutos de intento antes de abrir la solución.

**1. Listado (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Conexion-PDO|Conexión PDO]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Modos-De-Error-PDO|Modos de error]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Recuperar-Resultados|Recuperar resultados]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida]].* `listado.php`: conecta a `tienda` con `conectar()`, lee todos los productos ordenados por nombre y pinta una tabla Producto | Precio | Stock, con el precio en formato `2,50 €`. Si la conexión falla, guarda el error con `error_log()` y muestra solo "Error interno".

> [!success]- Solución
> ```php
> <?php
> require __DIR__ . '/../../config.php';
> try {
>     $pdo = conectar('tienda');
>     $productos = $pdo->query('SELECT id, nombre, precio, stock FROM producto ORDER BY nombre')->fetchAll();
> } catch (PDOException $e) {
>     error_log($e->getMessage());
>     exit('Error interno, inténtalo más tarde.');
> }
> ?>
> <table border="1">
>   <tr><th>Producto</th><th>Precio</th><th>Stock</th></tr>
>   <?php foreach ($productos as $p): ?>
>   <tr>
>     <td><?= htmlspecialchars($p['nombre']) ?></td>
>     <td><?= number_format($p['precio'], 2, ',', '.') ?> €</td>
>     <td><?= $p['stock'] ?></td>
>   </tr>
>   <?php endforeach; ?>
> </table>
> ```
> Comprobación: con `tienda.sql` recién cargado salen 4 filas, la primera "Agua".

**2. Alta con PRG (medio).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Validacion-En-Servidor|Validación en servidor]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Sentencias-Preparadas|Sentencias preparadas]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Mensajes-Flash|Mensajes flash]].* `alta.php`: formulario POST con nombre, precio y stock. Valida que el nombre no esté vacío, que el precio sea un número mayor que 0 y que el stock sea un entero mayor o igual que 0. Si hay errores, los muestra encima del formulario; si no, inserta con una sentencia preparada, guarda "Producto «X» añadido" en la sesión y redirige a `alta.php`, que muestra el mensaje una sola vez.

> [!success]- Solución
> ```php
> <?php
> session_start();
> require __DIR__ . '/../../config.php';
> $errores = [];
> if ($_SERVER['REQUEST_METHOD'] === 'POST') {
>     $nombre = trim($_POST['nombre'] ?? '');
>     $precio = filter_input(INPUT_POST, 'precio', FILTER_VALIDATE_FLOAT);
>     $stock  = filter_input(INPUT_POST, 'stock', FILTER_VALIDATE_INT, ['options' => ['min_range' => 0]]);
>     if ($nombre === '')                                    $errores[] = 'El nombre es obligatorio.';
>     if ($precio === false || $precio === null || $precio <= 0) $errores[] = 'El precio no es válido.';
>     if ($stock === false || $stock === null)               $errores[] = 'El stock no es válido.';
>     if (!$errores) {
>         $st = conectar('tienda')->prepare('INSERT INTO producto (nombre, precio, stock) VALUES (:nombre, :precio, :stock)');
>         $st->execute([':nombre' => $nombre, ':precio' => $precio, ':stock' => $stock]);
>         $_SESSION['flash'] = "Producto «{$nombre}» añadido.";
>         header('Location: alta.php');
>         exit;
>     }
> }
> $flash = $_SESSION['flash'] ?? '';
> unset($_SESSION['flash']);
> ?>
> <?php if ($flash): ?><p><?= htmlspecialchars($flash) ?></p><?php endif; ?>
> <?php foreach ($errores as $error): ?><p style="color: red"><?= $error ?></p><?php endforeach; ?>
> <form method="post">
>   <input name="nombre" placeholder="Nombre">
>   <input name="precio" placeholder="Precio (2.50)">
>   <input name="stock" type="number" min="0" placeholder="Stock">
>   <button>Añadir</button>
> </form>
> ```
> Comprobación: recargar tras añadir no duplica el producto; "2,50" con coma da "precio no válido" (`FILTER_VALIDATE_FLOAT` espera punto).

**3. Borrado seguro (medio).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/CRUD-Modular|CRUD modular]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Sentencias-Preparadas|Sentencias preparadas]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Mensajes-Flash|Mensajes flash]].* Añade a `listado.php` una columna con un botón "Borrar" por fila, que sea un formulario POST con el id en un campo oculto hacia `borrar.php`. `borrar.php` rechaza cualquier petición que no sea POST, valida que el id sea entero, borra con una sentencia preparada, deja un mensaje flash ("Producto borrado" o "No existe ese producto") y vuelve a `listado.php`, que lo muestra.

> [!success]- Solución
> ```php
> <!-- en listado.php, dentro del foreach (y session_start() + mensaje flash arriba, como en el ejercicio 2) -->
> <td>
>   <form method="post" action="borrar.php">
>     <input type="hidden" name="id" value="<?= $p['id'] ?>">
>     <button>Borrar</button>
>   </form>
> </td>
> ```
> ```php
> <?php
> // borrar.php
> session_start();
> require __DIR__ . '/../../config.php';
> if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
>     http_response_code(405);
>     exit('Método no permitido');
> }
> $id = filter_input(INPUT_POST, 'id', FILTER_VALIDATE_INT);
> if ($id) {
>     $st = conectar('tienda')->prepare('DELETE FROM producto WHERE id = ?');
>     $st->execute([$id]);
>     $_SESSION['flash'] = $st->rowCount() ? 'Producto borrado.' : 'No existe ese producto.';
> }
> header('Location: listado.php');
> exit;
> ```
> Comprobación: abrir `borrar.php?id=1` en la barra de direcciones devuelve "Método no permitido" y no borra nada.

**4. Servir un pedido entero o nada (medio-alto).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Consultas-Con-Varias-Tablas|Consultas con varias tablas]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Capa-De-Acceso-A-Datos|Capa de acceso a datos]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Transacciones-PDO|Transacciones]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Sentencias-Preparadas|Sentencias preparadas]].* Con `tienda_online`, escribe `servir_pedido(PDO $bd, string $pedido): string`. Regla de negocio: solo se sirve un pedido `PENDIENTE` cuyas líneas tengan todas cantidad > 0 y stock suficiente. Si se cumple, resta el stock de cada producto y pone el pedido en `FINALIZADO` en una sola transacción. Devuelve un mensaje. Pruébala con `PE1` (se sirve), `PE3` (205 ratones con stock 200: no) y `PE1` otra vez (ya no está pendiente).

> [!success]- Solución
> ```php
> <?php
> require_once 'pdo.php';   // conectar() con ERRMODE_EXCEPTION y FETCH_ASSOC
>
> // Capa de datos
> function lineas_pedido_pendiente(PDO $bd, string $pedido): array {
>     $stmt = $bd->prepare("SELECT l.cod_producto, l.cantidad, p.stock
>                           FROM pedido pe
>                           JOIN linea_pedido l ON l.cod_pedido = pe.codigo
>                           JOIN producto p     ON p.codigo = l.cod_producto
>                           WHERE pe.codigo = ? AND pe.estado = 'PENDIENTE'");
>     $stmt->execute([$pedido]);
>     return $stmt->fetchAll();
> }
> function descontar_stock(PDO $bd, string $pedido): void {
>     $bd->prepare('UPDATE producto p JOIN linea_pedido l ON p.codigo = l.cod_producto
>                   SET p.stock = p.stock - l.cantidad WHERE l.cod_pedido = ?')->execute([$pedido]);
> }
> function finalizar_pedido(PDO $bd, string $pedido): void {
>     $bd->prepare("UPDATE pedido SET estado = 'FINALIZADO' WHERE codigo = ?")->execute([$pedido]);
> }
>
> // Capa de negocio
> function servir_pedido(PDO $bd, string $pedido): string {
>     $lineas = lineas_pedido_pendiente($bd, $pedido);
>     if (!$lineas) {
>         return "$pedido: no existe o no está pendiente";
>     }
>     foreach ($lineas as $l) {
>         if ($l['cantidad'] <= 0 || $l['cantidad'] > $l['stock']) {
>             return "$pedido: no se puede servir ({$l['cod_producto']})";
>         }
>     }
>     try {
>         $bd->beginTransaction();
>         descontar_stock($bd, $pedido);
>         finalizar_pedido($bd, $pedido);
>         $bd->commit();
>         return "$pedido: servido";
>     } catch (PDOException $e) {
>         if ($bd->inTransaction()) {
>             $bd->rollBack();
>         }
>         error_log($e->getMessage());
>         return "$pedido: error interno";
>     }
> }
>
> $bd = conectar();
> foreach (['PE1', 'PE3', 'PE1'] as $p) {
>     echo servir_pedido($bd, $p), "\n";
> }
> ```
> Salida: `PE1: servido`, `PE3: no se puede servir (PR1)`, `PE1: no existe o no está pendiente`. Las reglas están en la capa de negocio; la de datos solo ejecuta SQL, y las tres funciones de datos comparten la conexión `$bd` para poder ir en la misma transacción. Para repetir, vuelve a importar `tienda.sql`.

## Ojo: material vs. PHP 8

| Tema | Lo que dice el material (puede salir así en el examen) | Lo que hace PHP 8 |
|---|---|---|
| Modo de error por defecto de PDO | El modo silencioso es el modo por defecto | Desde PHP 8.0 el modo por defecto es `ERRMODE_EXCEPTION`. Antes de PHP 8 sí era el silencioso. Ponerlo explícito siempre: funciona en cualquier versión |
| Concatenar en el bucle de la tabla | `<tr><td> + $row['name'] + </td></tr>` | En PHP se concatena con `.`; `+` es suma y con texto da error (en PHP 8, `TypeError`). La diapositiva tampoco escapa la salida: falta `htmlspecialchars()` |
| `htmlentities()` | Es la función para la salida | Vale, pero lo habitual es `htmlspecialchars()`: escapa lo necesario (`< > & " '`) sin tocar acentos ni la ñ |

Y en las soluciones del aula (se anotan en el concepto correspondiente; no son "otra forma de hacerlo"): sin `ERRMODE_EXCEPTION` explícito, `host=localhost:3306` en el DSN, `rowCount()` sobre un `SELECT`, salida sin escapar y atributos sin comillas, `print_r($e)` antes de `header()`, sin transacción al servir un pedido, y "los cinco más vendidos" ordenado por código con `LIMIT 2`.

## Dudas / por aclarar

- ¿En la prueba escrita de RA6 cuenta lo que dice la diapositiva (modo silencioso por defecto) o el comportamiento de PHP 8? → Preguntas para el profesor
- Las diapositivas dicen que las credenciales se limitan a conexiones locales con `GRANT ALL`: ¿qué usuario y permisos quiere David en las entregas? → Preguntas para el profesor
- La solución parcial "Registros de accesos web" usa una base `RegistrosWeb` y un array `$accesos` que no están en el aula (no hay `.sql` ni la definición del array).
- Resuelta (2026-11-20): el enunciado del RA6 confirma que la capa de datos es la de la misma aplicación de RA1, RA2 y RA3.

## Material de clase

- Diapositivas (copias en Markdown): PDO seguro y CRUD modular.
- Infografías: acceso a bases de datos con PDO (incrustada en [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/PDO|PDO]]) y patrón POST/Redirect/GET (incrustada en [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]]).
- Ejemplo del patrón PRG: gestion_alumnos.
- Esquemas: Pedidos.sql y tienda.sql (tienda_online).
- Soluciones: Tienda online (funciones de negocio), Tienda online CRUD y Registros de accesos web (parcial).
- Enunciado: RA6, parte práctica.
- Consulta secundaria: libro de Ganzábal (OCR sin revisar).

Al 2026-11-20 la sección del aula tiene: en actividades introductorias, "ARQUITECTURA PDO", "INTEGRAR DE UN CRUD EN PHP Y HTML", "ACCESO A BASE DE DATOS EN PHP CON PDO", "PATRON PRG - EVITA COMPORTAMIENTOS INDESEADOS" y "PATRON PRG - FUENTES"; en actividades de desarrollo, "ESQUEMA PEDIDOS", "ESQUEMA TIENDA_ONLINE", "SOLUCION TIENDA ONLINE", "SOLUCION TIENDA ONLINE CRUD" y "SOLUCION PARCIAL ACCESOS WEB"; y la tarea del RA6.

### Apuntes originales de clase

Texto de la sección en el aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
U.T. 4 Acceso a datos (RA6 completo)
U.T. 4 Actividades introductorias
ARQUITECTURA PDO
INTEGRAR DE UN CRUD EN PHP Y HTML
U.T. 4 Actividades procedimentales evaluables
RA6 Implementación de la capa de datos (50%)
Apertura: sábado, 12 de septiembre de 2026, 00:00
Cierre: viernes, 30 de octubre de 2026, 21:00
RA6 Prueba escrita (50%)
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]: formularios, arrays y funciones que usa el CRUD
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]: sesiones y estado
- Docker para DWES: el entorno donde se ejecutan los ejercicios
- Chuleta SQL de Año 1
