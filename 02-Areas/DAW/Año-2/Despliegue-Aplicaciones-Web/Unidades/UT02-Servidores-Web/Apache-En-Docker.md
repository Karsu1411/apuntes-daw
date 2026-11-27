---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "La imagen oficial httpd trae Apache sin instalar nada: contenido en /usr/local/apache2/htdocs, configuración en un único httpd.conf que se extrae y se monta, usuario daemon y logs a la salida del contenedor"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 2, 3 y 8"
aliases: ["Imagen httpd (Docker)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, tema/docker, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Apache en Docker (imagen httpd)

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

La imagen oficial **`httpd`** de Docker Hub es Apache tal como lo publica el proyecto. No hay que instalar nada: se arranca un contenedor, se monta el contenido y, si hace falta, una configuración propia. Cambian las rutas y las herramientas (no hay `apache2ctl` ni `a2enmod`), pero el servidor es el mismo.

## Sintaxis

```bash
docker run -d --name apache-httpd -p 8080:80 \
  -v "$PWD/web":/usr/local/apache2/htdocs/ \
  -v "$PWD/my-httpd.conf":/usr/local/apache2/conf/httpd.conf:ro \
  httpd:2.4
```

| | Imagen `httpd` |
|---|---|
| Ejecutable | `httpd` (en `/usr/local/apache2/bin/`) |
| Configuración | `/usr/local/apache2/conf/httpd.conf`, casi todo en uno (`conf/extra/` con `Include` comentados) |
| Contenido | `/usr/local/apache2/htdocs` |
| Usuario sin privilegios | `daemon` |
| Logs | Salida del contenedor: `docker logs -f apache-httpd`, formato `common` |
| Módulos | Descomentar su `LoadModule` en `httpd.conf` |
| Comprobar | `docker exec apache-httpd httpd -t` · `httpd -M` · `httpd -S` |

## Ejemplo mínimo

```bash
mkdir web && echo "<h1>Hola desde Docker</h1>" > web/index.html
docker run -d --name apache-httpd -p 8080:80 -v "$PWD/web":/usr/local/apache2/htdocs/ httpd:2.4
curl -I http://localhost:8080          # 200 · Server: Apache/2.4.xx (Unix)
docker run --rm httpd:2.4 cat /usr/local/apache2/conf/httpd.conf > my-httpd.conf   # para editarla
docker logs -f apache-httpd            # una línea por petición
```

Cómo verificarlo: `curl -I` da 200 y la página propia; `docker logs` enseña la petición; `docker exec apache-httpd grep -E "^(ServerRoot|Listen|User|Group|DocumentRoot)" /usr/local/apache2/conf/httpd.conf` muestra los parámetros activos.

## Errores encontrados

- Publicar `-p 80:80` con Apache también instalado en el equipo: puerto en uso. Dentro se deja `Listen 80` y se cambia solo el mapeo (`-p 8080:80`).
- Buscar los logs en ficheros dentro del contenedor: van a la salida estándar (accesos) y de errores (errores); con `docker rm -f` desaparecen con el contenedor.
- Usar `${APACHE_LOG_DIR}` en `httpd.conf`: es una variable de Ubuntu; aquí las rutas van completas.
- Esperar los parámetros del MPM de Ubuntu: el `Include` de `conf/extra/httpd-mpm.conf` viene comentado y se usan los valores compilados.
- Error de permisos al usar Docker: anteponer `sudo` o añadir el usuario al grupo `docker`.

## Cuándo usarlo frente a alternativas

- **Docker frente a Ubuntu:** para probar sin instalar, reproducir el mismo servidor en cualquier equipo y documentarlo como código (`docker run`, `Dockerfile`, `compose`). En Ubuntu, servicio fijo y herramientas `a2*` ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Ubuntu|Apache en Ubuntu]]).
- **Montar `httpd.conf` frente a imagen propia:** montar (`-v ...:ro`) para probar; `COPY` en un `Dockerfile` para distribuirla.

## Preguntas de repaso
En la imagen `httpd`, ¿dónde están la configuración y el contenido?;;`/usr/local/apache2/conf/httpd.conf` y `/usr/local/apache2/htdocs`.
¿Dónde van los logs de Apache en la imagen `httpd` y cómo se ven?;;A la salida del contenedor (accesos por la estándar, errores por la de errores); con `docker logs -f nombre`.
¿Cómo se activa un módulo en la imagen `httpd`?;;Descomentando su `LoadModule` en `httpd.conf` y reiniciando el contenedor.
¿Cómo se comprueba la sintaxis de una configuración para `httpd` sin tocar el contenedor en marcha?;;Con uno desechable: `docker run --rm -v "$PWD/my-httpd.conf":/usr/local/apache2/conf/httpd.conf:ro httpd:2.4 httpd -t`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Ubuntu|Apache en Ubuntu]]: la tabla comparativa de las dos formas
- Docker para DWES: un Apache en Docker funcionando a diario
