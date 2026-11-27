---
tipo: moc
ambito: daw/año-2/dw-entorno-servidor/unidades/ut02-insercion-de-codigo-en-paginas-web
estado: activo
fecha: 2026-10-27
resumen: "RA2: índice de la UT02, PHP embebido en HTML (sintaxis, comillas, echo, tipos y coerción, operadores, == frente a ===) y navegación con enlaces, formularios y header(), con una nota por concepto"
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

# UT02 — Inserción de código en páginas web

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/_MOC|Unidades]]

## Descripción

Una página PHP es un HTML con huecos: el servidor ejecuta el código de cada hueco, sustituye el hueco por lo que imprime y manda al navegador HTML puro. Los datos entran por la URL (GET) o el cuerpo (POST), se convierten de tipo solos (de ahí `===`) y la navegación se hace con enlaces y formularios en el cliente o con redirecciones en el servidor. La U.T. 2 cubre el **RA2 completo**.

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo (comprobado con PHP 8.0 en la imagen del entorno), errores, cuándo usarlo y 1–2 tarjetas (`flashcards/dwes`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27): 7 notas de concepto. Tramo 2 del plan de estudio; el HTML que necesita está en la [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 de DIW]].

## Enlaces clave

- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/PHP-Embebido-En-HTML|PHP embebido en HTML]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Variables-Y-Comentarios-PHP|Variables y comentarios en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Echo-Print-Y-Comillas|echo, print y comillas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Tipos-Y-Coercion-PHP|Tipos y coerción en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Operadores-PHP|Operadores de PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Comparacion-Estricta-PHP|== frente a === en PHP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Navegacion-Entre-Paginas|Navegación entre páginas]]

## HTML que necesita PHP

- Un documento es `<head>` (lo que sabe el navegador: metadatos, título, enlaces a CSS) y `<body>` (lo que ve el usuario).
- Etiqueta = apertura, atributos clave-valor, contenido y cierre: `<a href="https://ejemplo.com">Texto</a>`. `<img src="foto.jpg" alt="...">` no tiene cierre.
- Los espacios y saltos de línea seguidos cuentan como uno: el texto fluye según el ancho de la ventana.
- Para escribir `<`, `>` o `&` como texto se usan entidades: `&lt;`, `&gt;`, `&amp;`. Es lo que hace `htmlspecialchars()` con los datos del usuario.
- Comentarios `<!-- ... -->`: viajan por la red y se ven en el código fuente, aunque el navegador no los pinte. Nunca guardar ahí nada privado.
- Enlaces **relativos** (`carpeta/archivo.php`, dentro del mismo servidor) y **absolutos** (`http://sitio.com/pagina.html`).
- Al pedir una carpeta, Apache sirve su `index` (`index.html` o `index.php`).
- Listas (`ul`, `ol`, `li`) para elementos equivalentes; tablas (`table`, `tr`, `th`, `td`) solo para datos tabulares, no para maquetar.

Todo esto, a fondo, en la [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 de DIW]].

## La tarea de RA2

Enunciado: aplicación PHP que implementa uno o varios flujos del diseño de RA1, **sin base de datos** (variables, arrays y formularios), con sesiones (`session_start()` en cada página que la use), el nombre del usuario y los datos del formulario final guardados en la sesión, y una opción "Finalizar sesión" (`session_unset()` y `session_destroy()`) que vuelve a `index.php`. Rúbrica: 7 o más pantallas, 6 o más enlaces, 2 o más formularios con GET/POST bien usados, `<?php ?>` y `<?= ?>` en varias pantallas, sintaxis variada, todos los tipos y operadores, y `$_GET`, `$_POST` y `$_SESSION` con al menos 3 datos entre 2 o más páginas. El ejemplo de clase es el restaurante (login, categorías, productos y carrito).

## En mi entorno

- En clase: XAMPP con el directorio de trabajo enlazado en `htdocs` y Eclipse.
- En el portátil: Docker en `~/dev/daw/entorno-servidor`; `htdocs/` ya es la raíz web, así que no hace falta el enlace simbólico ni los `chmod`. PHP por consola: `docker compose exec web php -r 'echo "hola";'`.
- Ejercicios de esta nota en `htdocs/ejercicios/ut02-insercion-de-codigo/`.

**En clase:** En la máquina de clase, los ejercicios se guardan en `/home/programacion/php-entornotrabajo`, enlazado dentro de `htdocs` (`ln -s ... /opt/lampp/htdocs/php-entornotrabajo`), con `chmod o+x` en cada carpeta del camino para que Apache pueda entrar, y un enlace a `/opt/lampp/bin/php` en `/usr/local/bin/php` para usar `php` en la consola.

## Ejercicios

Archivos en `htdocs/ejercicios/ut02-insercion-de-codigo/`. Cada ejercicio mezcla varios conceptos. Al menos 10 minutos de intento antes de abrir la solución.

**Del aula, para mezclar:** de los 7 ejercicios, hacer el 3 (nota ponderada), el 4 (segundos a `H:MM:SS`) y el 6 (hora de llegada del ciclista), cada uno comprobando primero que el formulario se ha enviado y validando que lleguen números. Las soluciones de clase tienen los fallos de "Errores encontrados".

**1. Descuento bien hecho (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/PHP-Embebido-En-HTML|PHP en HTML]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Tipos-Y-Coercion-PHP|tipos]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Operadores-PHP|operadores]].* Un formulario POST con el total de la compra que, al enviarse, muestra el descuento del 15 % y el precio final con dos decimales. Al cargar la página por primera vez no debe salir ningún resultado ni aviso, y si el valor no es un número mayor que 0, un mensaje de error.

> [!success]- Solución
> ```php
> <?php
> $error = '';
> $resultado = null;
> if ($_SERVER['REQUEST_METHOD'] === 'POST') {
>     $total = filter_input(INPUT_POST, 'total', FILTER_VALIDATE_FLOAT);
>     if ($total === false || $total === null || $total <= 0) {
>         $error = 'Introduce un importe mayor que 0.';
>     } else {
>         $descuento = $total * 0.15;
>         $resultado = ['descuento' => $descuento, 'final' => $total - $descuento];
>     }
> }
> ?>
> <form method="post">
>   <label>Total: <input name="total" value="<?= htmlspecialchars($_POST['total'] ?? '') ?>"></label>
>   <button>Calcular</button>
> </form>
> <?php if ($error): ?><p style="color: red"><?= $error ?></p><?php endif; ?>
> <?php if ($resultado): ?>
>   <p>Descuento: <?= number_format($resultado['descuento'], 2, ',', '.') ?> €</p>
>   <p>A pagar: <?= number_format($resultado['final'], 2, ',', '.') ?> €</p>
> <?php endif; ?>
> ```
> Comprobación: 100 → descuento 15,00 € y a pagar 85,00 €; "abc" → mensaje de error; primera carga, sin avisos.

**2. Comparaciones y tipos (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Tipos-Y-Coercion-PHP|coerción]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Comparacion-Estricta-PHP|== y ===]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Echo-Print-Y-Comillas|comillas]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Operadores-PHP|ternario]].* Sin ejecutar, escribe qué imprime cada línea; después guárdalo como `tipos.php`, ejecútalo con `docker compose exec web php ejercicios/ut02-insercion-de-codigo/tipos.php` y compara.

```php
<?php
var_dump("27" + 15);
var_dump("Sam" . 25);
echo "[", true, "][", false, "]\n";
var_dump(123 == "123", 123 === "123");
var_dump(false == 0, false === 0);
var_dump(strpos("hola", "h") == false, strpos("hola", "h") === false);
$n = 7;
echo $n % 2 === 0 ? "par" : "impar", "\n";
echo 'Valor: $n\n', "\n", "Valor: $n\n";
```

> [!success]- Solución
> ```text
> int(42)
> string(5) "Sam25"
> [1][]
> bool(true)
> bool(false)
> bool(true)
> bool(false)
> bool(true)                   ← con == la posición 0 parece "no encontrado"
> bool(false)
> impar
> Valor: $n\n
> Valor: 7
> ```

**3. Mini-flujo con navegación (medio, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Navegacion-Entre-Paginas|navegación]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/PHP-Embebido-En-HTML|<?= ?>]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Operadores-PHP|??]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Comparacion-Estricta-PHP|===]].* Tres páginas: `index.php` con un enlace a `catalogo.php?categoria=bebidas` y otro a `catalogo.php?categoria=comidas`; `catalogo.php` muestra los productos de esa categoría (de un array) y un formulario GET de búsqueda por nombre; `detalle.php?id=...` muestra un producto o, si el id no existe, redirige a `index.php` con `header()`. Usa `<?= ?>` para pintar y escapa todo lo que venga de la URL.

> [!success]- Solución
> ```php
> <?php // datos.php
> $productos = [
>     1 => ['nombre' => 'Agua',     'categoria' => 'bebidas', 'precio' => 0.60],
>     2 => ['nombre' => 'Cerveza',  'categoria' => 'bebidas', 'precio' => 0.85],
>     3 => ['nombre' => 'Tortilla', 'categoria' => 'comidas', 'precio' => 3.00],
> ];
> ```
> ```php
> <?php // catalogo.php
> require 'datos.php';
> $categoria = $_GET['categoria'] ?? 'bebidas';
> $busca     = trim($_GET['q'] ?? '');
> ?>
> <h1><?= htmlspecialchars($categoria) ?></h1>
> <form method="get">
>   <input type="hidden" name="categoria" value="<?= htmlspecialchars($categoria) ?>">
>   <input name="q" value="<?= htmlspecialchars($busca) ?>" placeholder="Buscar">
>   <button>Buscar</button>
> </form>
> <ul>
> <?php foreach ($productos as $id => $p): ?>
>   <?php if ($p['categoria'] === $categoria && ($busca === '' || stripos($p['nombre'], $busca) !== false)): ?>
>     <li><a href="detalle.php?id=<?= $id ?>"><?= htmlspecialchars($p['nombre']) ?></a></li>
>   <?php endif; ?>
> <?php endforeach; ?>
> </ul>
> <a href="index.php">Volver</a>
> ```
> ```php
> <?php // detalle.php — la redirección va antes de cualquier HTML
> require 'datos.php';
> $id = filter_input(INPUT_GET, 'id', FILTER_VALIDATE_INT);
> if (!$id || !isset($productos[$id])) {
>     header('Location: index.php');
>     exit;
> }
> $p = $productos[$id];
> ?>
> <h1><?= htmlspecialchars($p['nombre']) ?></h1>
> <p><?= number_format($p['precio'], 2, ',', '.') ?> €</p>
> <a href="catalogo.php?categoria=<?= urlencode($p['categoria']) ?>">Volver al catálogo</a>
> ```
> Comprobación: `detalle.php?id=99` vuelve a `index.php` (en Network se ve un 302); buscar "cer" en bebidas deja solo la cerveza.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual.
2. **+3 días:** `catalogo.php` filtra además por precio máximo (otro campo del formulario GET) y valida que sea un número; `detalle.php` muestra el precio con `number_format`.
3. **+7 días:** un formulario POST "añadir al carrito" en `detalle.php` que guarda el id en la sesión y redirige (PRG, UT05).
4. **+21 días:** los productos en la base de datos con PDO (UT04) en lugar del array.
5. **Cada 21 días después:** reescribe el flujo separando presentación, negocio y datos en archivos distintos (tres capas, UT01).

## Ojo: material vs. PHP 8

Comprobado con PHP 8.0.30 (la imagen del entorno Docker) el 2026-10-27.

| Tema | Lo que dice el material (puede salir así en el examen) | Lo que hace PHP 8 |
|---|---|---|
| `"Sam" + 25` | Convierte "Sam" en 0 y da 25, sin error | Lanza `TypeError: Unsupported operand types: string + int` y para el script. Con texto que empieza por número (`"25abc" + 1`) da 26 y un aviso `A non-numeric value encountered` |
| Olvidar el `$` | PHP asume una constante inexistente y un 0 silencioso | `Error: Undefined constant "nombre"`: el script se para |
| `0 == "abc"` | (implícito en "la coerción iguala") | Desde PHP 8 es `false`: un número y un texto no numérico se comparan como texto. Las filas de la tabla del material (`123 == "123"`, `false == 0`) siguen siendo `true` |
| Buscar texto | `strpos(...) === false` | Sigue siendo correcto; PHP 8 añade `str_contains($cadena, "h")`, que devuelve directamente `true` o `false` |
| Desplazamiento de bits | La tabla del libro escribe `$var» N` y `$var «N` | Son `<<` (izquierda) y `>>` (derecha); la tabla los tiene impresos al revés |

## Dudas / por aclarar

- RA2 no tiene prueba escrita en el aula; ¿el 50 % restante de RA2 se evalúa de otra forma? → Preguntas para el profesor
- ~~La tabla de operadores sale del "texto base": ¿es el libro de Ganzábal del MOC?~~ Resuelto (2026-11-03): sí, págs. 42-43 del libro, con la misma errata en `<<` y `>>`. → Preguntas para el profesor

## Cómo lo aplico

En cualquier página: lógica PHP arriba (leer `$_GET`/`$_POST` con `??`, validar, calcular, redirigir si hace falta) y HTML abajo con `<?= htmlspecialchars(...) ?>` en los huecos. Comparaciones siempre con `===` salvo que se quiera la conversión. Enlaces para navegar, formularios GET para buscar, POST para cambiar algo y `header()` para volver tras procesar.

## Material de clase

- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas]]: el ciclo petición-respuesta que hay debajo
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]: formularios, bucles, arrays y funciones
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]: sesiones y PRG
- Adjuntos: ejercicios, soluciones, restaurante, tabla de operadores y navegación cliente-servidor
- Copias en Markdown de las diapositivas de básicos de HTML y primeros pasos de PHP
- Diseño de Interfaces Web: HTML y CSS en detalle

### Apuntes originales de clase

Texto de la sección en el aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
U.T. 2  Inserción de código en páginas web (RA2 completo)
U.T. 2 Actividades introductorias
BÁSICOS HTML
PRIMEROS PASOS DE PHP
OPERADORES PHP
Imagen del texto base.
U.T. 2 Actividades de desarrollo
CREACIÓN DE UN DIRECTORIO DE TRABAJO PARA EJECUTAR PÁGINAS Y CÓDIGO PHP
1.Abrir una consola.
2. Creación del directorio de trabajo en nuestro /home/programacion.
mkdir php-entornotrabajo
3.Enlace al directorio de Apache
ln -s /home/programacion/php-entornotrabajo /opt/lampp/htdocs/php-entornotrabajo
4. Permisos para que Apache puede ejecutar las páginas.
chmod o+x /home
chmod o+x /home/programacion
chmod o+x /home/programacion/php-entornotrabajo
5. Crear enlace simbólico al ejecutable de php.
ln -s /opt/lampp/bin/php /usr/local/bin/php
EJERCICIOS U.T.2
SOLUCIÓN EJERCICIOS U.T.2
NAVEGACIÓN
SOLUCIÓN RESTAURANTE
U.T. 2 Actividades procedimentales evaluables
RA2 Implementación de la capa de presentación (50%)
Apertura: sábado, 12 de septiembre de 2026, 00:00
Cierre: lunes, 26 de octubre de 2026, 23:59
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]
