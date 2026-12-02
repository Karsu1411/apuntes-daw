---
tipo: moc
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-10-27
resumen: "RA1 y RA2: índice de la UT02, Apache como servidor web en Ubuntu y en Docker, con una nota por concepto, ejercicios que los mezclan, la práctica de Apache2 y la prueba del 30-11"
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

# UT02 — Servidores web

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/_MOC|Unidades — Despliegue]]

## Descripción

La UT2 trata **Apache** como servidor web: instalado en Ubuntu (`apache2`) y con la imagen oficial `httpd` de Docker. Parámetros, módulos, sitios virtuales, control de acceso, HTTPS, logs, pruebas y documentación. La fuente es el libro del aula "Introducción a servidores web con Apache" (10 capítulos). Cada concepto tiene su nota, pensada como documentación para consultar al configurar: qué es, sintaxis, ejemplo con cómo verificarlo, errores, cuándo usarlo y tarjetas (`flashcards/despliegue`).

| RA | Peso en el módulo | Esta UT cuenta | Instrumentos |
|---|---|---|---|
| RA1 | 15 % | 20 % del RA | Cuaderno 10 %, prueba práctica 5 %, prueba de evaluación 5 % |
| RA2 · Implanta aplicaciones web en servidores web | 25 % | 90 % del RA | Cuaderno 10 %, prueba práctica 10 %, prueba de evaluación 70 % |

CE: RA1 c (instalar y configurar servidores web), f (pruebas de funcionamiento), i (documentar); RA2 a (parámetros de administración), b (módulos), c (sitios virtuales), d (autenticación y control de acceso), e (certificados), f (asegurar las comunicaciones), g (documentación), h (ajustes para implantar aplicaciones), i (virtualización y contenedores), j (gestión de logs).

Fechas (aviso del profesor del 17-11, aproximadas): el **23-11** se da toda la UT2 en clase (leer antes los apuntes); el **30-11**, dudas de la práctica (1.ª hora), kahoot (2.ª) y **prueba de la UT2** (3.ª). Ese mismo día cierran el cuaderno de aula RA1 y RA2 (19:00) y la práctica de Apache2 (23:59). Las casillas con fecha están en el MOC del módulo.

## Estado actual

Convertida al formato por concepto el 2026-11-20 (antes, una sola nota `formato/clase` del 2026-10-27): 23 notas de concepto con sus tarjetas, y aquí los ejercicios que mezclan conceptos, el entorno y el material de clase. Lo próximo: la clase del 23-11, la práctica de Apache2 (en grupo) y el cuaderno, y la prueba del 30-11.

## Enlaces clave

**El servidor web**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Servidor-Web|Servidor web]] (y Apache frente a Nginx)
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Ubuntu|Apache en Ubuntu]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Docker|Apache en Docker (imagen httpd)]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Aplicar-Cambios-De-Configuracion|Aplicar cambios de configuración]]

**Parámetros de administración**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Directivas-Y-Contextos|Directivas y contextos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Directivas-Basicas|Directivas básicas]] (`Listen`, `ServerName`, `DocumentRoot`, `DirectoryIndex`)
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Listado-De-Carpetas|Listado de carpetas (Options Indexes)]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Usuario-De-Apache|Usuario de Apache y permisos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Keep-Alive|Keep-alive y tiempos de conexión]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/MPM|MPM (modelo de procesamiento)]]

**Módulos**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Modulos-De-Apache|Módulos de Apache]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Redirecciones|Redirecciones (Redirect y mod_rewrite)]]

**Sitios virtuales**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Sitios-Virtuales|Sitios virtuales]]

**Autenticación y control de acceso**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso|Control de acceso con Require]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Autenticacion-Basica|Autenticación básica]]

**HTTPS y certificados**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Certificados-Digitales|Certificados digitales]] (y Let's Encrypt)
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache|HTTPS en Apache]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Cabeceras-De-Seguridad|Cabeceras de seguridad y no revelar información]]

**Logs**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Logs-De-Apache|Logs de Apache]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Configuracion-De-Logs|Configuración de logs y rotación]]

**Pruebas y documentación**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Funcionamiento|Pruebas de funcionamiento]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Carga|Pruebas de carga con ab]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Documentacion-Del-Servidor|Documentación del servidor web]]

## En mi entorno

- En el aula y en la práctica: Ubuntu con `apache2` 2.4 (comandos con `sudo`). En WSL sin systemd, `sudo service apache2 reload|restart` en lugar de `systemctl`.
- Máquina virtual propia: Ubuntu Server 24.04 en KVM/QEMU con quickemu (`~/VMs/ubuntu-server-24.04.conf`, `port_forwards=("8080:80" "8443:443")`, en plural), usuario `julinho`, host `servidor-tornillo`, por SSH con `ssh -p 22220 julinho@localhost`. Desde el navegador del portátil: `/etc/hosts` con `127.0.0.1 tienda.test blog.test` y la URL con el puerto (`:8080`, `:8443`). Para Apache, las peticiones del portátil llegan desde la pasarela de QEMU (`10.0.2.2`), no desde 127.0.0.1.
- En el portátil: solo Docker con la imagen `httpd:2.4` (no se instala Apache en el sistema), en el puerto 8080 para no chocar con el 80 del entorno de DWES. `curl` y `openssl` para las pruebas.
- Carpeta de ejercicios: `~/dev/daw/despliegue/ejercicios/ut02/`.
- Cómo lo aplico: el `htdocs` de DWES lo sirve un Apache dentro de Docker (`php:8.0-apache`), la misma pieza. Cuando una página de DWES dé 403, mirar los permisos del usuario de Apache; cuando dé 404, el `DocumentRoot`; y para cualquier cambio de configuración, la rutina `httpd -t` y reinicio del contenedor.

## Ejercicios

Cada ejercicio mezcla varios conceptos. Todo con Docker en `~/dev/daw/despliegue/ejercicios/ut02/`, sin instalar nada. Al menos 10 minutos de intento antes de abrir la solución. Son distintos de la práctica de Apache2 (que se hace en Ubuntu y se entrega).

**1. Apache con contenido propio y logs (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Docker|Apache en Docker]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Logs-De-Apache|Logs de Apache]].* Arranca `httpd:2.4` con nombre `apache-httpd` en el puerto 8080 sirviendo una carpeta `web/` con un `index.html` propio. Comprueba con `curl -I` el código y la cabecera `Server`, pide una página que no existe y localiza las dos peticiones en los logs.

> [!success]- Solución
> ```bash
> mkdir -p web && echo "<h1>Hola desde Apache en Docker</h1>" > web/index.html
> docker run -d --name apache-httpd -p 8080:80 -v "$PWD/web":/usr/local/apache2/htdocs/ httpd:2.4
> curl -I http://localhost:8080/          # 200 OK · Server: Apache/2.4.xx (Unix)
> curl -I http://localhost:8080/nada.html # 404 Not Found
> docker logs apache-httpd | tail -2      # dos líneas en formato common: ... "GET / HTTP/1.1" 200 ... y ... 404 ...
> ```

**2. Configuración propia: redirección y sin versión (medio).** *Mezcla: [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Docker|Apache en Docker]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Modulos-De-Apache|Módulos de Apache]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Redirecciones|Redirecciones]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Cabeceras-De-Seguridad|Cabeceras de seguridad]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Aplicar-Cambios-De-Configuracion|Aplicar cambios de configuración]].* Extrae `httpd.conf` de la imagen a `my-httpd.conf`, activa `mod_rewrite`, añade una regla que redirija `/antigua` a `/` con un 301, y `ServerTokens Prod`. Comprueba la sintaxis con un contenedor desechable antes de usarla, arráncala y verifica la redirección y la cabecera `Server`.

> [!success]- Solución
> ```bash
> docker run --rm httpd:2.4 cat /usr/local/apache2/conf/httpd.conf > my-httpd.conf
> sed -i 's/^#LoadModule rewrite_module/LoadModule rewrite_module/' my-httpd.conf
> cat >> my-httpd.conf <<'CONF'
> ServerTokens Prod
> RewriteEngine On
> RewriteRule ^/antigua$ / [R=301,L]
> CONF
> docker run --rm -v "$PWD/my-httpd.conf":/usr/local/apache2/conf/httpd.conf:ro httpd:2.4 httpd -t   # Syntax OK
> docker rm -f apache-httpd
> docker run -d --name apache-httpd -p 8080:80 -v "$PWD/web":/usr/local/apache2/htdocs/ \
>   -v "$PWD/my-httpd.conf":/usr/local/apache2/conf/httpd.conf:ro httpd:2.4
> curl -I http://localhost:8080/antigua   # 301 · Location: http://localhost:8080/ · Server: Apache
> ```
> Si se añade la regla sin descomentar el `LoadModule`, `httpd -t` falla con `Invalid command 'RewriteEngine'`: el módulo no está cargado.

**3. Dos sitios virtuales y una zona privada (medio-alto).** *Mezcla: [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Sitios-Virtuales|Sitios virtuales]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso|Control de acceso]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Autenticacion-Basica|Autenticación básica]].* Con la misma `my-httpd.conf`, define `tienda.test` y `blog.test` en el puerto 80 del contenedor, cada uno con su carpeta, y protege `/privado` de la tienda con autenticación básica (usuario `ana`). Comprueba los dos sitios con `curl -H "Host: ..."`, qué sitio responde a `otro.test`, y los códigos 401 y 200 de la zona privada. Decodifica la cabecera `Authorization` que envía `curl -v`.

> [!success]- Solución
> ```bash
> mkdir -p sitios/tienda/privado sitios/blog
> echo "<h1>Tienda</h1>" > sitios/tienda/index.html
> echo "<h1>Privado</h1>" > sitios/tienda/privado/index.html
> echo "<h1>Blog</h1>" > sitios/blog/index.html
> docker run --rm httpd:2.4 htpasswd -nbB ana clave > .htpasswd
> cat >> my-httpd.conf <<'CONF'
> <VirtualHost *:80>
>     ServerName tienda.test
>     DocumentRoot /sitios/tienda
>     <Directory /sitios/tienda>
>         Require all granted
>     </Directory>
>     <Directory /sitios/tienda/privado>
>         AuthType Basic
>         AuthName "Zona privada"
>         AuthUserFile /usr/local/apache2/conf/.htpasswd
>         Require valid-user
>     </Directory>
> </VirtualHost>
> <VirtualHost *:80>
>     ServerName blog.test
>     DocumentRoot /sitios/blog
>     <Directory /sitios/blog>
>         Require all granted
>     </Directory>
> </VirtualHost>
> CONF
> docker rm -f apache-httpd
> docker run -d --name apache-httpd -p 8080:80 -v "$PWD/sitios":/sitios:ro \
>   -v "$PWD/.htpasswd":/usr/local/apache2/conf/.htpasswd:ro \
>   -v "$PWD/my-httpd.conf":/usr/local/apache2/conf/httpd.conf:ro httpd:2.4
> docker exec apache-httpd httpd -S                          # muestra los dos sitios y el de por defecto
> curl -H "Host: tienda.test" http://localhost:8080/         # Tienda
> curl -H "Host: blog.test" http://localhost:8080/           # Blog
> curl -H "Host: otro.test" http://localhost:8080/           # Tienda: el primer sitio definido
> curl -I -H "Host: tienda.test" http://localhost:8080/privado/            # 401 · WWW-Authenticate: Basic realm="Zona privada"
> curl -I -u ana:clave -H "Host: tienda.test" http://localhost:8080/privado/   # 200
> curl -v -u ana:clave -H "Host: tienda.test" http://localhost:8080/privado/ 2>&1 | grep -i authorization
> echo YW5hOmNsYXZl | base64 -d                              # ana:clave
> docker rm -f apache-httpd
> ```
> Los módulos de autenticación (`auth_basic`, `authn_file`, `authz_user`) vienen cargados en la imagen; si `httpd -t` se queja de `AuthType`, comprobarlo con `httpd -M`.

## Dudas / por aclarar

- El libro remite a un "panel de Grafana del apartado de logs" y a la segunda mitad de ese apartado (herramientas de gestión de logs), y la sección de pruebas de carga se corta a mitad de frase ("con contenedores se ve con:"). Está así también en el original del aula (comprobado el 2026-11-20): falta ese contenido → Preguntas para el profesor.
- Los capítulos sobre implantación de aplicaciones (proxy inverso con `proxy_http`) se anuncian pero no están en el libro todavía.
- `.htaccess` se anuncia en el capítulo 6 ("lo veremos más adelante") pero no se desarrolla.
- ¿Entra en la prueba del 30-11 la parte de Docker (imagen `httpd`) o solo Ubuntu?

## Material de clase

- Libro del aula: "Introducción a servidores web con Apache" (versión para imprimir, 10 capítulos).
- Enunciado de la práctica: Configuración de un servidor Apache2.

### Apuntes originales de clase

Texto de la sección en el aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
UT2: Servidores web
Evaluación
Cuaderno de aula: RA1: 10 % · RA2: 10 %
Prueba práctica: RA1: 5 % · RA2: 10 %
Prueba de evaluación: RA1: 5 % · RA2: 70 %
Introducción a servidores web con Apache (Libro)
Cuaderno de Aula RA1 UT2 (Tarea)
Cuaderno de Aula RA2 UT2 (Tarea)
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue]]: HTTP, códigos y Docker
- Docker para DWES: un Apache en Docker funcionando a diario
