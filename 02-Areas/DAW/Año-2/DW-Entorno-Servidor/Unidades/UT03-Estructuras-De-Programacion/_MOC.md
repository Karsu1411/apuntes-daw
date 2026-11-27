---
tipo: moc
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-10-27
resumen: "RA3: índice de la UT03, formularios GET y POST, estructuras de control, arrays, funciones y reglas de negocio en PHP, con una nota por concepto, ejercicios que los mezclan y la entrega de RA3"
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

# UT03 — Estructuras de programación

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/_MOC|Unidades]]

## Descripción

PHP recibe la petición, lee los datos de `$_GET` o `$_POST`, decide con `if` qué hacer, recorre arrays con bucles para buscar, contar o pintar, y agrupa cada regla en una función con nombre. La regla de negocio vive en el servidor: el formulario solo propone, el servidor comprueba con sus datos. La U.T. 3 cubre el **RA3 completo**: implementación de la capa de negocio (50 %, enunciado) y prueba escrita (50 %).

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo (comprobado con PHP 8.0 en la imagen del entorno), errores, cuándo usarlo y 1–2 tarjetas (`flashcards/dwes`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27): 11 notas de concepto. Tramo 2 del plan de estudio; la lógica se transfiere de la UT02 de Python y de la UT02 de DWEC.

## Enlaces clave

**Formularios**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Formularios-GET-Y-POST|Formularios: GET y POST]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Campos-De-Formulario-En-PHP|Qué envía cada campo de formulario]]

**Estructuras de control**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Estructuras-De-Control-PHP|if, elseif y switch en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Bucles-PHP|Bucles en PHP]]

**Arrays**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Arrays-PHP|Arrays en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Foreach|foreach]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Ordenar-Arrays|Ordenar y convertir arrays]]

**Funciones**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Funciones-PHP|Funciones en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Ambito-Y-Referencias-PHP|Ámbito y paso por referencia en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Include-Y-Require|include y require]]

**Capa de negocio**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Reglas-De-Negocio|Reglas de negocio]]

## El ejemplo del restaurante

La aplicación de clase (`restauranteRN`) es el modelo para la tarea del RA3:

- Datos en arrays (`bd.php`): categorías y productos con código, nombre, descripción, precio, stock y categoría.
- Funciones de negocio: `obtener_productos_categoria()`, `obtener_informacion_producto()`, `annadir_carrito()`, `obtener_carrito()`.
- Sesión: `$_SESSION['usuario']` y `$_SESSION['carrito']` (código de producto → unidades).
- **RN1 — validar login:** si usuario y contraseña coinciden, abre sesión y redirige a las categorías; si no, vuelve al login con `?error=1`.
- **RN2 — stock:** las unidades del carrito más las nuevas no pueden superar el stock; si lo superan, redirige con `?stockLleno=1` y se muestra el aviso.

## En mi entorno

- En clase: XAMPP en `/opt/lampp`, con el directorio de trabajo enlazado en `htdocs`, y Eclipse para PHP (pasos en "Apuntes originales de clase"; capturas fuera del vault: añadir a programas, icono en el escritorio y directorio de trabajo).
- En el portátil: Docker en `~/dev/daw/entorno-servidor` y PhpStorm en vez de Eclipse. No hace falta el enlace simbólico de clase: `htdocs` de la carpeta ya es la raíz web.
- Ejercicios de esta nota en `htdocs/ejercicios/ut03-estructuras-de-programacion/` (`http://localhost/ejercicios/ut03-estructuras-de-programacion/...`); la entrega en `htdocs/entregas/ra3-capa-de-negocio/`.
- La carpeta antigua `htdocs/ut03-estructuras-de-programacion/` tiene lo que se hizo en clase el 06-10 (login, categorías, productos).

## Ejercicios

Archivos en `htdocs/ejercicios/ut03-estructuras-de-programacion/`. Cada ejercicio mezcla varios conceptos. Al menos 10 minutos de intento antes de abrir la solución.

**Del aula, para mezclar (interleaving):** de los 25 ejercicios, hacer el 7 (aprobado/suspenso), el 16 (tres tramos), el 19 (factura con total), el 22 (cuatro tramos de nota), el 24 (total y media por fila) y el 25 (catálogo con resumen final). Son los patrones de RA3: decisión por tramos, cálculo por fila y acumulado al final. Soluciones de clase de algunos en el zip de soluciones (ojo con el fallo del 21).

**1. Estado del stock con función (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Arrays-PHP|arrays]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Foreach|foreach]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Funciones-PHP|funciones]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Estructuras-De-Control-PHP|if / elseif]].* Rehaz el ejercicio 21 del aula: un array de productos (nombre, precio, stock), una función `estado_stock(int $unidades): string` con los tramos 0 → "Sin stock", 1–5 → "Stock bajo", más de 5 → "Stock disponible", y una tabla Producto | Precio | Stock | Estado. Al final, una fila con el número de productos sin stock. Prueba con stocks 0, 5 y 6.

> [!success]- Solución
> ```php
> <?php
> $productos = [
>     ['nombre' => 'Camiseta',   'precio' => 20, 'stock' => 10],
>     ['nombre' => 'Pantalón',   'precio' => 40, 'stock' => 5],
>     ['nombre' => 'Zapatillas', 'precio' => 60, 'stock' => 0],
>     ['nombre' => 'Chaqueta',   'precio' => 80, 'stock' => 6],
> ];
>
> // Clasifica las unidades en tres tramos (el 5 todavía es "bajo")
> function estado_stock(int $unidades): string {
>     if ($unidades === 0) {
>         return 'Sin stock';
>     } elseif ($unidades <= 5) {
>         return 'Stock bajo';
>     }
>     return 'Stock disponible';
> }
>
> $sinStock = 0;
> echo '<table border="1"><tr><th>Producto</th><th>Precio</th><th>Stock</th><th>Estado</th></tr>';
> foreach ($productos as $p) {
>     if ($p['stock'] === 0) {
>         $sinStock++;
>     }
>     echo "<tr><td>{$p['nombre']}</td><td>{$p['precio']} €</td><td>{$p['stock']}</td><td>" . estado_stock($p['stock']) . '</td></tr>';
> }
> echo "<tr><td colspan='4'>Productos sin stock: $sinStock</td></tr></table>";
> ```
> Comprobación: Pantalón (5) sale "Stock bajo", Chaqueta (6) "Stock disponible" y el contador vale 1.

**2. Carrito con regla de stock en el servidor (medio).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Formularios-GET-Y-POST|formularios]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Reglas-De-Negocio|reglas de negocio]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Arrays-PHP|arrays]].* Página `tienda.php` con un array `$productos` indexado por código (`1 => ['nombre' => 'Cerveza', 'stock' => 10]`, etc.) y, por cada producto, un formulario POST que solo envía `codigo` y `unidades`. Escribe cuatro funciones: `buscar_producto($codigo, $productos)` (devuelve el producto o `null`), `unidades_en_carrito($codigo)`, `puede_anadir($codigo, $unidades, $productos)` (regla: lo que hay en el carrito más lo nuevo no supera el stock) y `anadir_al_carrito($codigo, $unidades)`. El carrito vive en `$_SESSION['carrito']` (código → unidades). Valida que las unidades sean un entero mayor o igual que 1 y que el producto exista; tras el POST, redirige a `tienda.php` con un mensaje flash ("Añadido" o el error) y muestra el carrito con un `foreach`.

> [!success]- Solución
> ```php
> <?php
> session_start();
> $productos = [
>     1 => ['nombre' => 'Cerveza',  'stock' => 10],
>     2 => ['nombre' => 'Vino',     'stock' => 3],
>     3 => ['nombre' => 'Tortilla', 'stock' => 0],
> ];
>
> function buscar_producto(int $codigo, array $productos): ?array {
>     return $productos[$codigo] ?? null;
> }
>
> function unidades_en_carrito(int $codigo): int {
>     return $_SESSION['carrito'][$codigo] ?? 0;
> }
>
> // RN: lo que ya hay en el carrito más lo nuevo no puede superar el stock del servidor
> function puede_anadir(int $codigo, int $unidades, array $productos): bool {
>     $producto = buscar_producto($codigo, $productos);
>     return $producto !== null && unidades_en_carrito($codigo) + $unidades <= $producto['stock'];
> }
>
> function anadir_al_carrito(int $codigo, int $unidades): void {
>     $_SESSION['carrito'][$codigo] = unidades_en_carrito($codigo) + $unidades;
> }
>
> if ($_SERVER['REQUEST_METHOD'] === 'POST') {
>     $codigo   = filter_input(INPUT_POST, 'codigo', FILTER_VALIDATE_INT);
>     $unidades = filter_input(INPUT_POST, 'unidades', FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
>     if (!$codigo || !$unidades || buscar_producto($codigo, $productos) === null) {
>         $_SESSION['flash'] = 'Datos no válidos.';
>     } elseif (!puede_anadir($codigo, $unidades, $productos)) {
>         $_SESSION['flash'] = 'No hay stock suficiente.';
>     } else {
>         anadir_al_carrito($codigo, $unidades);
>         $_SESSION['flash'] = 'Añadido.';
>     }
>     header('Location: tienda.php');
>     exit;
> }
>
> $flash = $_SESSION['flash'] ?? '';
> unset($_SESSION['flash']);
> ?>
> <?php if ($flash): ?><p><?= htmlspecialchars($flash) ?></p><?php endif; ?>
> <?php foreach ($productos as $codigo => $p): ?>
>   <form method="post">
>     <?= htmlspecialchars($p['nombre']) ?> (stock <?= $p['stock'] ?>)
>     <input type="hidden" name="codigo" value="<?= $codigo ?>">
>     <input type="number" name="unidades" min="1" value="1">
>     <button>Añadir</button>
>   </form>
> <?php endforeach; ?>
> <h2>Carrito</h2>
> <ul>
> <?php foreach ($_SESSION['carrito'] ?? [] as $codigo => $unidades): ?>
>   <li><?= htmlspecialchars($productos[$codigo]['nombre']) ?>: <?= $unidades ?></li>
> <?php endforeach; ?>
> </ul>
> ```
> Comprobación: añadir 2 vinos y luego 2 más da "No hay stock suficiente"; cambiar el código oculto a 99 con DevTools da "Datos no válidos"; la tortilla nunca se puede añadir.

**3. Total con reglas (medio-alto, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Funciones-PHP|funciones]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Foreach|foreach]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Reglas-De-Negocio|reglas de negocio]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Include-Y-Require|require]].* Amplía el ejercicio 2: cada producto tiene `precio`, y una función `total_carrito(array $carrito, array $productos): float` recorre el carrito y suma precio × unidades. Reglas: si el total pasa de 50 €, 10 % de descuento; el IVA (10 %) se aplica después del descuento. Muestra una tabla Producto | Unidades | Importe y, debajo, subtotal, descuento, IVA y total, con dos decimales. Escribe primero los casos de prueba: total 40 € (sin descuento) y total 60 € (con descuento).

> [!success]- Solución
> ```php
> <?php
> // Suma precio × unidades de cada línea del carrito
> function total_carrito(array $carrito, array $productos): float {
>     $total = 0;
>     foreach ($carrito as $codigo => $unidades) {
>         $total += $productos[$codigo]['precio'] * $unidades;
>     }
>     return $total;
> }
>
> // RN: más de 50 € tiene un 10 % de descuento
> function descuento(float $subtotal): float {
>     return $subtotal > 50 ? $subtotal * 0.10 : 0;
> }
>
> $subtotal  = total_carrito($_SESSION['carrito'] ?? [], $productos);
> $descuento = descuento($subtotal);
> $base      = $subtotal - $descuento;
> $iva       = $base * 0.10;                       // el IVA va después del descuento
> printf('Subtotal: %.2f € · Descuento: %.2f € · IVA: %.2f € · Total: %.2f €',
>     $subtotal, $descuento, $iva, $base + $iva);
> ```
> Comprobación: 40 € → descuento 0, IVA 4,00, total 44,00. 60 € → descuento 6,00, base 54, IVA 5,40, total 59,40.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual.
2. **+3 días:** separa en `datos.php` (el array), `negocio.php` (las funciones) y la página (formulario y HTML), unidos con `require_once`.
3. **+7 días:** el carrito en `$_SESSION` con PRG y mensajes flash (UT05 y UT04).
4. **+21 días:** los productos en MariaDB con PDO (UT04) y la regla de stock comprobada contra la base de datos.
5. **Cada 21 días después:** una regla de negocio nueva de tu proyecto de RA1 (`RN-0X`), con su función, su mensaje de error y sus casos de prueba en los bordes.

## Ojo: material vs. PHP 8

| Tema | Lo que dice el material (puede salir así en el examen) | Lo que hace PHP 8 |
|---|---|---|
| Clave que no existe | Acceder a una clave inexistente genera un error fatal | Da un aviso (`Warning: Undefined array key`), el valor es `null` y el script sigue. Lo correcto sigue siendo comprobarla con `??` o `isset()` |
| Qué es verdadero en un `if` | Cualquier valor distinto de cero es verdadero | También son falsos `""`, `"0"`, `0.0`, `null`, `[]` y `false`. Todo lo demás es verdadero (incluido `"0.0"` y `" "`) |
| Bucle infinito | La diapositiva escribe `if fuel > 1` | Debe ser `while ($fuel > 1)`: un `if` no repite |
| `sort()` | El dibujo muestra que conserva las claves `A, B, C` | `sort()` renumera las claves a `0, 1, 2`; para conservarlas, `asort()`. El texto de la diapositiva sí lo dice bien |

## Dudas / por aclarar

- Hay dos cuestionarios en el aula (arrays y funciones), sin hacer y con un solo intento cada uno: ¿cuentan para nota? Hacerlos después de las tarjetas, no antes. → Preguntas para el profesor
- ¿La prueba escrita de RA3 evalúa con el material (por ejemplo, "error fatal" con claves inexistentes) o con PHP 8? → Preguntas para el profesor

## Cómo lo aplico

En la tarea del RA3, cada criterio de la rúbrica es una parte de esta nota: decisiones (`if` de cada regla, con su alternativa y su error), bucles (listados, búsquedas, recuentos), arrays (datos y carrito en `$_SESSION`), al menos cuatro funciones de negocio con parámetros y `return`, formularios que validan y avisan, y comentarios que expliquen cada regla. El patrón es el del restaurante, corrigiendo sus dos fallos: stock leído en el servidor y redirecciones antes de cualquier HTML.

## Material de clase

- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]: el CRUD sobre estas estructuras
- Docker para DWES
- Adjuntos: ejercicios, soluciones y restaurante con RN1 y RN2
- Enunciado y rúbrica de la tarea RA3: implementación de la capa de negocio
- Copias en Markdown de las diapositivas de formularios, estructuras de control, arrays, funciones; infografía de recorrido de arrays

### Apuntes originales de clase

Texto de la sección en el aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
U.T.3 Estructuras de programación ( RA3 completo)
U.T. 3 Actividades introductorias
FORMULARIOS
ESTRUCTURAS DE CONTROL
ARRAYS
EVOLUCIÓN DEL RECORRIDO DE ARRAYS
FUNCIONES
Manual php de funciones
U.T. 3 Actividades de desarrollo
INSTALACIÓN Y CONFIGURACIÓN DE ECLIPSE PARA PHP
1.Descargar eclipse para php
2.Descomprimirlo en Descarga y mover a la carpeta.
mv eclipse ../php-eclipse.
3. Referenciarlo a programas.
4. Sacar icono al escritorio.
5. Cambiar el workspace a php-workspace.
EJERCICIOS DE ESTRUCTURAS DE CONTROL Y ARRAYS
SOLUCIÓN EJERCICIOS UT3
RESTAURANTE CON 2 REGLAS DE NEGOCIO
RN1-Validar login password
RN2: Validar que las unidades no superen el stock
UT3 CUESTIONARIO DE ARRAYS EN PHP
UT3 CUESTIONARIO DE FUNCIONES
U.T. 3 Actividades procedimentales evaluables
RA3 Implementación de la capa de negocio (50%)
Apertura: sábado, 12 de septiembre de 2026, 00:00
Cierre: martes, 3 de noviembre de 2026, 23:59
RA3 Prueba escrita (50%)
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]: los arrays pasan a ser tablas
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]: el carrito en la sesión
