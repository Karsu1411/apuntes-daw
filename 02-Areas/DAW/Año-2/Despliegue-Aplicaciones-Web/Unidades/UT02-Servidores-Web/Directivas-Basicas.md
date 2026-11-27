---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Listen fija puertos, ServerName el nombre del servidor o del sitio, DocumentRoot la carpeta que se sirve y DirectoryIndex el fichero que se da al pedir una carpeta"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 3 «Parámetros de administración»"
aliases: ["Listen, ServerName y DocumentRoot (Apache)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Directivas básicas

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Unas pocas directivas deciden dónde escucha Apache, cómo se llama y qué sirve. Con ellas se entiende cualquier sitio: `Listen` (puertos), `ServerName` (nombre), `DocumentRoot` (carpeta de contenido) y `DirectoryIndex` (qué fichero se da cuando la URL apunta a una carpeta).

## Sintaxis

| Directiva | Para qué | En Ubuntu está en |
|---|---|---|
| `Listen 80` · `Listen 192.168.1.10:8000` | Puertos (y opcionalmente IP) en que escucha; puede haber varias | `ports.conf` |
| `ServerName localhost` | Nombre del servidor; en un sitio, el que se compara con `Host` | `conf-available/servername.conf`, cada sitio |
| `ServerAdmin correo` | Correo que aparece en algunas páginas de error (informativo) | Cada sitio |
| `DocumentRoot /var/www/html` | Carpeta donde se buscan los ficheros pedidos | `sites-available/000-default.conf` |
| `DirectoryIndex index.html index.php` | Fichero índice, por orden de preferencia | `mods-enabled/dir.conf` |

## Ejemplo mínimo

```bash
sudo mkdir -p /var/www/html/imagenes
echo "logo" | sudo tee /var/www/html/imagenes/logo.txt
curl http://localhost/imagenes/logo.txt   # DocumentRoot + ruta de la URL = /var/www/html/imagenes/logo.txt
```

Cómo verificarlo: la ruta de la URL se busca dentro de `DocumentRoot`; `grep -rn "DocumentRoot" /etc/apache2/` dice qué valor usa cada sitio.

## Errores encontrados

- Apache no arranca porque otro programa ocupa el puerto de `Listen`: `sudo ss -tlnp | grep :80` dice quién lo tiene.
- Buscar `DocumentRoot` en `apache2.conf` de Ubuntu: está en el sitio `000-default.conf` (en la imagen `httpd`, en `httpd.conf`).
- Un `DocumentRoot` fuera de `/var/www/` da 403: Ubuntu deniega todo el disco salvo `/var/www/` ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso|Control de acceso]]).

## Cuándo usarlo frente a alternativas

- **Puerto con `Listen` frente a mapeo en Docker:** dentro de un contenedor se deja `Listen 80` y se cambia el puerto publicado con `-p`.
- **`ServerName` global frente al del sitio:** el global solo identifica al servidor (y quita `AH00558`); el de cada `<VirtualHost>` decide qué sitio responde.

## Preguntas de repaso
¿Qué hace `DocumentRoot`?;;Fija la carpeta donde Apache busca los ficheros que sirve: la ruta de la URL se busca dentro de ella.
¿Qué hace `DirectoryIndex index.html index.php`?;;Si la URL apunta a una carpeta, sirve el primero de esos ficheros que exista.
¿Qué pasa si el puerto de `Listen` ya está en uso?;;Apache no arranca e indica el error; `ss -tlnp` muestra qué proceso lo ocupa.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Directivas-Y-Contextos|Directivas y contextos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Listado-De-Carpetas|Listado de carpetas]]: qué pasa si no hay fichero índice
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Sitios-Virtuales|Sitios virtuales]]: `ServerName` y `DocumentRoot` por sitio
