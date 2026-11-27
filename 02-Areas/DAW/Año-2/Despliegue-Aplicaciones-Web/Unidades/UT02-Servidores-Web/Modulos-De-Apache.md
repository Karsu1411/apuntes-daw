---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Casi todo lo que hace Apache lo hace un módulo, y cada módulo trae sus directivas: se activan con a2enmod en Ubuntu o descomentando LoadModule en httpd, y se listan con apache2ctl -M"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 4 «Módulos»"
aliases: ["Módulos (Apache)"]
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

# Módulos de Apache

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Un **módulo** añade una funcionalidad concreta a Apache (reescribir URL, cabeceras, TLS, autenticación...). El núcleo solo recibe la petición y reparte el trabajo. Cada módulo aporta sus directivas, y **solo se pueden usar las de los módulos cargados**.

## Sintaxis

Tres nombres para el mismo módulo:

| Dónde | Nombre |
|---|---|
| Documentación | `mod_rewrite` |
| Directiva `LoadModule` | `rewrite_module` |
| Comandos de Ubuntu | `rewrite` (`a2enmod rewrite`) |

```bash
apache2ctl -M                    # cargados: (static) compilados, (shared) .so
a2query -m                       # activos en Ubuntu
cat /etc/apache2/mods-available/rewrite.load   # LoadModule rewrite_module /usr/lib/apache2/modules/mod_rewrite.so
sudo a2enmod rewrite             # crea los enlaces en mods-enabled (y activa dependencias)
sudo a2dismod rewrite
sudo apache2ctl configtest && sudo systemctl restart apache2
sudo apt install libapache2-mod-security2   # módulos que no vienen con apache2
```

En la imagen `httpd`: `#LoadModule rewrite_module modules/mod_rewrite.so` → quitar el `#`, comprobar con `httpd -t` y ver con `httpd -M`.

Habituales: `rewrite`, `headers`, `deflate`, `expires`, `status`, `alias`/`dir`/`mime`/`autoindex` (ya en uso), `ssl`, `proxy` + `proxy_http`, `auth_basic` + `authz_*`.

## Ejemplo mínimo

```bash
apache2ctl -M | grep -E "ssl|headers|rewrite"   # nada: ninguno cargado en una instalación limpia
sudo a2enmod headers
sudo apache2ctl configtest && sudo systemctl restart apache2
apache2ctl -M | grep headers                    # headers_module (shared)
```

Cómo verificarlo: `-M` muestra el nombre `<nombre>_module` y si es `static` o `shared`.

## Errores encontrados

- `Invalid command 'RewriteEngine', perhaps misspelled or defined by a module not included in the server configuration` (`AH00526`): si la directiva está bien escrita, es un **módulo sin activar**.
- `a2enmod` con el nombre de `LoadModule` (`headers_module`) en lugar del corto (`headers`).
- `reload` tras activar un módulo: `a2enmod` recomienda `restart`.
- Activar módulos "por si acaso": cada módulo sin uso es superficie de ataque y hay que justificarlo en la documentación.

## Cuándo usarlo frente a alternativas

- **Estático frente a dinámico (DSO, `.so`):** los estáticos van compilados y no se pueden quitar; los dinámicos se activan y desactivan sin tocar el programa (`so_module`, estático, es el que carga a los demás).
- **`a2enmod` frente a escribir el `LoadModule` a mano en Ubuntu:** `a2enmod`, que además activa las dependencias y avisa (`proxy_http` necesita `proxy`).

## Preguntas de repaso
¿Qué indica el error `Invalid command 'RewriteEngine' ... defined by a module not included`?;;Que la directiva es de un módulo que no está cargado (`mod_rewrite`).
Los tres nombres de un módulo de Apache, con el ejemplo de rewrite;;`mod_rewrite` (documentación), `rewrite_module` (`LoadModule`) y `rewrite` (`a2enmod`).
¿Cómo se activa un módulo en Ubuntu y en la imagen `httpd`?;;Ubuntu: `a2enmod nombre` y `restart`. Imagen: descomentar su `LoadModule` en `httpd.conf` y reiniciar el contenedor.
Comando que lista los módulos cargados y si son estáticos o dinámicos;;`apache2ctl -M` (en la imagen, `httpd -M`).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Redirecciones|Redirecciones]]: el flujo completo con `mod_rewrite`
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/MPM|MPM]]: el MPM también es un módulo
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache|HTTPS en Apache]]: `mod_ssl`
