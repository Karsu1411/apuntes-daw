---
tipo: moc
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-10-27
resumen: "RA4: índice de la UT05, memoria en un protocolo sin estado (cookies, sesiones, logout, login y su seguridad), con una nota por concepto, ejercicios que los mezclan y sus variantes para la cola"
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

# UT05 — Aplicaciones web

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/_MOC|Unidades]]

## Descripción

La U.T. 5 cubre el **RA4 completo** (aplicaciones web): cómo dar memoria a un protocolo sin estado con cookies y sesiones de PHP, cerrar sesión, montar un login y protegerlo. El patrón PRG y los mensajes flash, que la unidad usa, están en la [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04]]. El RA4 se evalúa al 50 % con la práctica (implementación web) y al 50 % con una prueba escrita.

Fuente principal: las diapositivas «Construyendo memoria en la web» del profesor. Lo que no está en ellas (defensas contra el secuestro de sesión, `password_hash`) está marcado como ampliado en su nota.

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo ejecutable, errores, cuándo usarlo y 1–2 tarjetas (`flashcards/dwes`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27): 7 notas de concepto. Es lo que se da ahora en clase: va por la vía mínima del plan de estudio hasta que la vía desde cero llegue a DWES (tramo 2).

## Enlaces clave

**El problema**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/HTTP-Sin-Estado|HTTP sin estado]]

**Guardar estado**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|Cookies]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]] (incluye cookies frente a sesiones)
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesion-Sin-Cookies|Sesión sin cookies]] (el id en la URL o en el formulario)

**Usuarios y seguridad**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-Sesiones|Autenticación con sesiones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cerrar-Sesion|Cerrar sesión]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|Secuestro de sesión]]

**De la UT04, que se usan aquí**
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]] y [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Mensajes-Flash|mensajes flash]]

## En mi entorno

- Docker en `~/dev/daw/entorno-servidor`. Ver los archivos de sesión: `docker compose exec web ls -l /tmp` y `docker compose exec web cat /tmp/sess_<id>`, con el id copiado de DevTools.
- Las cookies de `localhost` se ven en DevTools → Application → Cookies → `http://localhost`. Borrarlas ahí es la forma rápida de empezar una sesión nueva.
- Ejercicios en `htdocs/ejercicios/ut05-aplicaciones-web/`.
- Cómo lo aplico en las entregas: `session_start()` en la primera línea de cada página que use la sesión (o en un `sesion.php` común con `require_once`), el usuario y el carrito en `$_SESSION`, nada que decida permisos en cookies, `session_regenerate_id(true)` al validar el login, logout completo y todo formulario que cambie datos con PRG.

## Ejercicios

Cada ejercicio mezcla varios conceptos. Archivos en `htdocs/ejercicios/ut05-aplicaciones-web/`. Al menos 10 minutos de intento antes de abrir la solución.

**1. Preferencia con cookie (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|Cookies]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Validacion-En-Servidor|Validación en servidor]].* `tema.php` con dos enlaces, "Claro" y "Oscuro" (`?tema=claro` / `?tema=oscuro`), que guardan la elección en una cookie de 30 días y redirigen a la misma página sin el parámetro. La página pinta el fondo según la cookie (claro si no hay) y tiene un enlace "Olvidar" que borra la cookie. Comprueba en DevTools que la cookie aparece, cambia su valor a mano a `oscuro` y recarga.

> [!success]- Solución
> ```php
> <?php
> $permitidos = ['claro', 'oscuro'];
> if (isset($_GET['tema']) && in_array($_GET['tema'], $permitidos, true)) {
>     setcookie('tema', $_GET['tema'], time() + 30 * 24 * 3600);
>     header('Location: tema.php');
>     exit;
> }
> if (isset($_GET['olvidar'])) {
>     setcookie('tema', '', time() - 3600);
>     header('Location: tema.php');
>     exit;
> }
> $tema = in_array($_COOKIE['tema'] ?? '', $permitidos, true) ? $_COOKIE['tema'] : 'claro';
> ?>
> <body style="background: <?= $tema === 'oscuro' ? '#222' : '#fff' ?>; color: <?= $tema === 'oscuro' ? '#eee' : '#222' ?>">
>   <p>Tema: <?= $tema ?></p>
>   <a href="?tema=claro">Claro</a> · <a href="?tema=oscuro">Oscuro</a> · <a href="?olvidar=1">Olvidar</a>
> </body>
> ```
> Comprobación: si en DevTools se cambia la cookie a un valor raro (`rojo`), la página sigue en claro porque solo acepta los valores permitidos: lo que viene del cliente se valida.

**2. Alta de alumnos con PRG (medio).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Mensajes-Flash|Mensajes flash]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|Escapar la salida]].* Rehaz el ejemplo de clase `gestion_alumnos` en un solo archivo: formulario POST con el nombre, lista de alumnos guardada en la sesión, PRG, nombre obligatorio (con un mensaje flash de error si llega vacío), un botón "Vaciar lista" (POST) y nada de avisos al entrar la primera vez. Recarga después de añadir y comprueba que no se duplica.

> [!success]- Solución
> ```php
> <?php
> session_start();
> if ($_SERVER['REQUEST_METHOD'] === 'POST') {
>     if (isset($_POST['vaciar'])) {
>         $_SESSION['alumnos'] = [];
>     } else {
>         $nombre = trim($_POST['nombre'] ?? '');
>         if ($nombre === '') {
>             $_SESSION['flash'] = 'El nombre es obligatorio.';
>         } else {
>             $_SESSION['alumnos'][] = $nombre;
>         }
>     }
>     header('Location: alumnos.php');
>     exit;
> }
> $flash = $_SESSION['flash'] ?? '';
> unset($_SESSION['flash']);
> ?>
> <?php if ($flash): ?><p style="color: red"><?= $flash ?></p><?php endif; ?>
> <form method="post">
>   <input name="nombre" placeholder="Nombre">
>   <button>Añadir</button>
>   <button name="vaciar" value="1">Vaciar lista</button>
> </form>
> <ul>
> <?php foreach ($_SESSION['alumnos'] ?? [] as $nombre): ?>
>   <li><?= htmlspecialchars($nombre) ?></li>
> <?php endforeach; ?>
> </ul>
> ```
> Comprobación: en Network, cada alta es un POST con respuesta 302 seguido de un GET 200; recargar no añade nada; `<b>Ana</b>` sale como texto.

**3. Login, zona privada y logout (medio-alto, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Autenticacion-Con-Sesiones|Autenticación con sesiones]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|Secuestro de sesión]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cerrar-Sesion|Cerrar sesión]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]].* Tres archivos: `login.php` (formulario POST; usuario y contraseña de prueba guardados en un array del propio script, con la contraseña como hash de `password_hash()`; si coinciden, `session_regenerate_id(true)`, guarda el usuario en la sesión y redirige a `privada.php`; si no, vuelve al login con un mensaje), `privada.php` (si no hay usuario en la sesión, redirige al login; si lo hay, lo saluda y muestra un enlace "Salir") y `salir.php` (logout completo). Con DevTools, comprueba que el valor de `PHPSESSID` cambia al entrar y desaparece al salir.

> [!success]- Solución
> ```php
> <?php // login.php
> session_start();
> // Usuario de prueba del ejercicio; el hash se genera con password_hash('prueba', PASSWORD_DEFAULT)
> $usuarios = ['ana' => password_hash('prueba', PASSWORD_DEFAULT)];
> $error = '';
> if ($_SERVER['REQUEST_METHOD'] === 'POST') {
>     $usuario = $_POST['usuario'] ?? '';
>     $clave   = $_POST['clave'] ?? '';
>     if (isset($usuarios[$usuario]) && password_verify($clave, $usuarios[$usuario])) {
>         session_regenerate_id(true);          // id nuevo tras autenticar
>         $_SESSION['usuario'] = $usuario;
>         header('Location: privada.php');
>         exit;
>     }
>     $error = 'Usuario o contraseña incorrectos.';
> }
> ?>
> <?php if ($error): ?><p style="color: red"><?= $error ?></p><?php endif; ?>
> <form method="post">
>   <input name="usuario" placeholder="Usuario">
>   <input name="clave" type="password" placeholder="Contraseña">
>   <button>Entrar</button>
> </form>
> ```
> ```php
> <?php // privada.php
> session_start();
> if (!isset($_SESSION['usuario'])) {
>     header('Location: login.php');
>     exit;
> }
> ?>
> <p>Hola, <?= htmlspecialchars($_SESSION['usuario']) ?>. <a href="salir.php">Salir</a></p>
> ```
> ```php
> <?php // salir.php
> session_start();
> $_SESSION = [];
> setcookie(session_name(), '', time() - 3600, '/');
> session_destroy();
> header('Location: login.php');
> exit;
> ```
> Comprobación: abrir `privada.php` sin haber entrado lleva al login; tras entrar, el `PHPSESSID` es distinto del que había en el login; tras salir, volver atrás con el navegador y recargar `privada.php` lleva otra vez al login.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual, sin mirar.
2. **+3 días:** dos usuarios con rol (`admin` y `alumno`); `admin.php` solo deja entrar al rol `admin` y al otro le muestra "Acceso denegado" con código 403.
3. **+7 días:** el login con PRG y mensaje flash de error, y un contador de visitas a la zona privada que se reinicia al salir.
4. **+21 días:** los usuarios en una tabla de MariaDB con PDO (columna `hash`), alta de usuario con `password_hash()` y sentencia preparada (mezcla con la [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04]]).
5. **Cada 21 días después:** la variante 4 desde una carpeta vacía, con la guardia en un `auth.php` común y la cookie de sesión con `httponly` y `samesite`.

## Ojo: material vs. PHP 8

Comprobado con PHP 8.0.30 (la imagen del entorno Docker) el 2026-10-27.

| Tema | Lo que dice el material (puede salir así en el examen) | Lo que hace PHP de verdad | Nota |
|---|---|---|---|
| Id en la URL | PHP reescribe solo los enlaces y los formularios añadiendo el id | Solo con `session.use_trans_sid = 1`; por defecto está a 0 y `session.use_only_cookies = 1` | [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesion-Sin-Cookies|Sesión sin cookies]] |
| Seguridad de las sesiones | "Totalmente seguro", "caja negra inalcanzable" | Los datos están en el servidor, pero quien robe `PHPSESSID` entra | [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Secuestro-De-Sesion|Secuestro de sesión]] |
| `session_destroy()` | Resetea todo el estado (logout) | Borra el archivo del servidor; no vacía `$_SESSION` ni la cookie | [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cerrar-Sesion|Cerrar sesión]] |
| Dónde se guardan | `/var/lib/php/sessions` | Depende de `session.save_path`: esa es la ruta de Debian/Ubuntu; en la imagen oficial de PHP, `/tmp` | [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]] |

## Dudas / por aclarar

- RA4 (30-11) no tiene enunciado ni prueba escrita en el aula: ¿sigue la misma aplicación de RA2, RA3 y RA6? → Preguntas para el profesor
- ¿David pide en las entregas el logout completo (vaciar `$_SESSION` y borrar la cookie) o basta con `session_unset()` + `session_destroy()` como en RA2? → Preguntas para el profesor

## Material de clase

- Diapositivas (copia en Markdown): gestión del estado en HTTP.
- Infografía: patrón POST/Redirect/GET (incrustada en [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]]).
- Ejemplo: gestion_alumnos.
- Infografías (copias en Markdown; el PNG original, en el espejo):
  - Autenticación segura con JSON (2026-11-23): usuarios y roles en un JSON con `password_hash`, fuera de htdocs o con `.htaccess`.
  - Cookies y sesiones (2026-11-25): comparativa, atributos de las cookies, `php.ini` seguro y qué guardar en cada mecanismo.
  - Sesiones y expiración (2026-11-26): `gc_maxlifetime`, `cookie_lifetime` y cierre por 20 minutos de inactividad.

### Apuntes originales de clase

Texto de la sección en el aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
U.T. 5 Aplicaciones web (RA4 Completo)
U.T. 5 Actividades introductorias
GESTIÓN DEL ESTADO EN HTTP
U.T. 5 Actividades de desarrollo
PATRON PRG - FUENTES
U.T. 5 Actividades procedimentales evaluables
RA4 Implementación web (50%)
Apertura: sábado, 12 de septiembre de 2026, 00:00
Cierre: lunes, 30 de noviembre de 2026, 21:00
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]: PRG con mensajes flash en el CRUD
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código]]: `header()` y la navegación
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]: el carrito en `$_SESSION` del restaurante
- Docker para DWES
