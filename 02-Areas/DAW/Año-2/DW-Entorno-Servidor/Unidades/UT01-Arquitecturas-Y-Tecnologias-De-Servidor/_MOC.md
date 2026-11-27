---
tipo: moc
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-10-27
resumen: "RA1: índice de la UT01, arquitectura web de tres capas, protocolo HTTP (petición, respuesta, cabeceras y códigos de estado), DevTools y entorno XAMPP, con una nota por concepto y la revisión de la prueba escrita"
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

# UT01 — Arquitecturas y tecnologías de servidor

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/_MOC|Unidades]]

## Descripción

La web es texto que viaja por cables: el navegador pide un recurso con una línea de texto y unas cabeceras, el servidor contesta con un código, unas cabeceras, una línea en blanco y el contenido, y el navegador repite el ciclo por cada recurso que necesita. Detrás del servidor web está la lógica (PHP) y detrás de ella los datos (SQL): tres capas con un lenguaje y un sitio de ejecución cada una.

La U.T.1 cubre el **RA1 completo**: práctica de instalación (25 %), diseño de una aplicación de tres capas (50 %) y prueba escrita (25 %).

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo, errores, cuándo usarlo y 1–2 tarjetas (`flashcards/dwes`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27): 8 notas de concepto. Primera unidad de DWES en el tramo 2 del plan de estudio.

## Enlaces clave

- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Arquitectura-De-Tres-Capas|Arquitectura de tres capas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Protocolo-HTTP|Protocolo HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Ciclo-Peticion-Respuesta|Ciclo petición-respuesta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Peticion-HTTP|Petición HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Respuesta-HTTP|Respuesta HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Codigos-De-Estado-HTTP|Códigos de estado HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Pestana-Network|Pestaña Network de las DevTools]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Entorno-XAMPP|Entorno de desarrollo: XAMPP]]

## Las tareas de RA1

- **Práctica de instalación (25 %):** carpeta `practicaRA1/` en Apache (en el portátil, `htdocs/entregas/ra1-instalacion-entorno/`) con un `saludo.php` que lee el nombre de la URL (`?nombre=David`), saluda y muestra el servidor (`$_SERVER['SERVER_SOFTWARE']`); petición `GET` a mano con telnet y comentario de las cabeceras en la consola y en la pestaña Red.
- **Diseño de una aplicación de tres capas (50 %):** documento de análisis y diseño (sin programar) de una aplicación que digitaliza un proceso real: descripción del sistema, usuarios, requisitos funcionales numerados (`RF-01`), reglas de negocio numeradas (`RN-01`) y relacionadas con los requisitos, modelo de datos (E/R, lógico y físico), prototipos de pantallas con sus mensajes y validaciones, y diagrama de navegación. Es la base de la tarea del RA3.

Enunciados: instalación y diseño de tres capas; ejemplo del profesor: saludo.php.

## En mi entorno

- En el portátil no hay XAMPP: Docker en `~/dev/daw/entorno-servidor` con las mismas versiones (PHP 8.0, MariaDB 10.4, phpMyAdmin en `http://localhost:8081`). La consola de la BD es `docker compose exec db mysql -u root`.
- Los usuarios de MariaDB se crean con `@'%'`, no con `@localhost`.
- DevTools: `F12` o `Ctrl+Shift+I` → pestaña Red / Network; recargar con la pestaña abierta para ver todas las peticiones.
- Petición a mano sin telnet: `curl -v http://localhost/` (muestra petición y respuesta) o `printf 'GET / HTTP/1.1\r\nHost: localhost\r\n\r\n' | nc localhost 80`.
- Ejercicios de esta nota en `htdocs/ejercicios/ut01-arquitecturas/`.

## Ejercicios

Con el entorno encendido (`docker compose up -d` en `~/dev/daw/entorno-servidor`). Archivos en `htdocs/ejercicios/ut01-arquitecturas/`. Cada ejercicio mezcla varios conceptos. Al menos 10 minutos de intento antes de abrir la solución.

**1. Saludo seguro (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Entorno-XAMPP|entorno]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Peticion-HTTP|parámetros de la URL]], `htmlspecialchars` (UT04).* Rehaz el `saludo.php` de la práctica de RA1: lee `nombre` de la URL, saluda ("Hola X") o dice "Hola, invitado" si no llega, y muestra el software del servidor y el método de la petición. Que `?nombre=<b>Ana</b>` salga como texto, no en negrita.

> [!success]- Solución
> ```php
> <?php
> $nombre = htmlspecialchars($_GET['nombre'] ?? 'invitado');
> ?>
> <!DOCTYPE html>
> <html lang="es">
> <head><meta charset="UTF-8"><title>Saludo</title></head>
> <body>
>   <h1>Hola, <?= $nombre ?></h1>
>   <p>Servidor: <?= $_SERVER['SERVER_SOFTWARE'] ?></p>
>   <p>Método: <?= $_SERVER['REQUEST_METHOD'] ?></p>
> </body>
> </html>
> ```
> Comprobación: `http://localhost/ejercicios/ut01-arquitecturas/saludo.php?nombre=David` dice "Hola, David" y "Apache/2.4..."; sin parámetro, "Hola, invitado" y ningún aviso.

**2. HTTP a mano (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Peticion-HTTP|petición]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Respuesta-HTTP|respuesta]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Codigos-De-Estado-HTTP|códigos de estado]].* Desde la terminal, pide `saludo.php?nombre=David` escribiendo tú la petición. Identifica en la respuesta la línea de estado, `Content-Type`, `Server` y la línea en blanco. Repite pidiendo un archivo que no existe y otra vez quitando la cabecera `Host`. Anota los tres códigos de estado.

> [!success]- Solución
> ```bash
> printf 'GET /ejercicios/ut01-arquitecturas/saludo.php?nombre=David HTTP/1.1\r\nHost: localhost\r\n\r\n' | nc localhost 80
> printf 'GET /no-existe.php HTTP/1.1\r\nHost: localhost\r\n\r\n' | nc localhost 80
> printf 'GET / HTTP/1.1\r\n\r\n' | nc localhost 80
> # o, con curl, que enseña petición (>) y respuesta (<):
> curl -v 'http://localhost/ejercicios/ut01-arquitecturas/saludo.php?nombre=David'
> ```
> Resultado esperado: `200 OK` con `Content-Type: text/html; charset=UTF-8`; `404 Not Found`; y `400 Bad Request` sin `Host`. Si `nc` no está instalado, usar solo `curl -v`.

**3. Contar peticiones (medio, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Ciclo-Peticion-Respuesta|ciclo petición-respuesta]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Pestana-Network|Network]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Respuesta-HTTP|Content-Type]], [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Codigos-De-Estado-HTTP|404]].* Crea `pagina.html` que enlace una hoja `estilo.css`, un `script.js` y dos imágenes, una de ellas con un nombre que no existe. Ábrela con la pestaña Network abierta y apunta cuántas peticiones hay, el tipo (`Content-Type`) de cada una y cuál da error. Después explica, en tres líneas y sin mirar, por qué una página son varias peticiones.

> [!success]- Solución
> ```html
> <!DOCTYPE html>
> <html lang="es">
> <head>
>   <meta charset="UTF-8">
>   <link rel="stylesheet" href="estilo.css">
>   <script src="script.js"></script>
> </head>
> <body>
>   <img src="foto.png" alt="existe">
>   <img src="no-existe.png" alt="no existe">
> </body>
> </html>
> ```
> Resultado esperado: 5 peticiones (más el `favicon.ico` que pide el navegador por su cuenta): el HTML `text/html` 200, el CSS `text/css`, el JS `text/javascript`, `foto.png` `image/png` y `no-existe.png` con 404. El navegador recibe primero el HTML y, al construir el DOM, pide cada recurso que nombra.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual y su explicación en tres líneas.
2. **+3 días:** sirve `pagina.html` desde `saludo.php` (PHP que genera el HTML) y compara en Network el `Content-Type` y el tamaño frente al HTML estático.
3. **+7 días:** pide con `curl -v` la página, su CSS y la imagen que no existe, y anota línea de estado, `Content-Type` y `Server` de cada respuesta.
4. **+21 días:** provoca un 500 (un error fatal en `saludo.php`), localízalo en el log con `docker compose logs web` y explica en qué capa falló.
5. **Cada 21 días después:** analiza con Network una web real (número de peticiones, la más lenta, tipos y algún 3xx o 4xx) y explica el ciclo completo.

## Ojo: material vs. lo que pasa de verdad

| Tema | Lo que dice el material (puede salir así en el examen) | Lo que pasa de verdad |
|---|---|---|
| Petición mínima | Basta con el método, la URI, la versión y un salto de línea | En HTTP/1.0 sí. En HTTP/1.1 la cabecera `Host` es obligatoria (Apache contesta `400 Bad Request` sin ella), como hace el enunciado de RA1 |
| `GRANT ... IDENTIFIED BY` | La guía crea el usuario y lo vuelve a identificar en el `GRANT` | MariaDB lo acepta; MySQL 8 lo eliminó. Lo seguro: `CREATE USER` y luego `GRANT` sin `IDENTIFIED BY` |
| Puerto | La conexión va al puerto 80 | Solo en HTTP; en HTTPS es el 443 |

## Dudas / por aclarar

- La guía de XAMPP lleva el encabezado "UD 4 - Mapeo objeto relacional (ORM)" y es de 2024: ¿es la misma que se usa este curso o hay una más reciente? → Preguntas para el profesor

## Cómo lo aplico

Cuando una página PHP no hace lo esperado, abrir la pestaña Network antes que nada: muestra si la petición fue GET o POST, qué datos llevó, el código de estado (200, 302 en una redirección PRG, 404, 500) y el `Content-Type` de la respuesta. Al diseñar cualquier entrega, separar qué va en cada capa: lo que ve el usuario, las reglas que decide PHP y lo que se guarda en la base de datos.

## Material de clase

- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]: la capa de presentación con PHP
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]: cómo se le da memoria a un protocolo sin estado
- Resumen de HTTP y arquitectura web
- Adjuntos: infografía de tres capas y guía de instalación de XAMPP
- Copias en Markdown de las diapositivas del protocolo HTTP y del ciclo petición-respuesta

### Apuntes originales de clase

Texto de la sección en el aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
U.T.1 Arquitecturas y tecnologías de servidor (RA1 Completo)
U.T. 1 Actividades introductorias
Imagen generada por ChatGPT
El protocolo HTTP
Presentación generada por Gemini
Ciclo Petición/Respuesta
Presentación generada por Gemini.
U.T. 1 Actividades de desarrollo
INSTALACIÓN DE XAMPP
U.T. 1 Actividades procedimentales evaluables
RA1- Práctica de instalación de entorno de desarrollo (25%)
Apertura: sábado, 12 de septiembre de 2026, 00:00
Cierre: viernes, 18 de septiembre de 2026, 20:01
RA1 - Diseño de aplicación de arquitectura de 3 capas (50%).
Apertura: sábado, 12 de septiembre de 2026, 00:00
Cierre: lunes, 28 de septiembre de 2026, 23:59
RA1 - PRUEBA ESCRITA (25%)
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]: cómo se le da memoria a un protocolo sin estado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 de DWEC]]: el mismo ciclo visto desde el navegador
