---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "La configuración son directivas (nombre y valores) que valen según el contexto: global, VirtualHost, Directory o .htaccess; apache2.conf solo incluye al resto y grep -rn encuentra dónde se define cada una"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 3 «Parámetros de administración»"
aliases: ["Directivas y contextos (Apache)"]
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

# Directivas y contextos

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

La configuración de Apache está hecha de **directivas**: una línea con un nombre y uno o varios valores que controla un aspecto del servidor. Dónde se escribe importa: el **contexto** decide a qué afecta. En Ubuntu el fichero principal casi solo tiene `Include`, así que una directiva puede estar en cualquiera de los ficheros cargados.

## Sintaxis

```apache
Listen 80                      # global: todo el servidor
<VirtualHost *:80>             # un sitio
    ServerName tienda.test
    <Directory /var/www/tienda>  # una carpeta y lo que contiene
        Options -Indexes
    </Directory>
</VirtualHost>
```

| Contexto | Afecta a |
|---|---|
| Global | Todo el servidor |
| `<VirtualHost>` | Un sitio |
| `<Directory>` | Una carpeta del disco y su contenido |
| `.htaccess` | Una carpeta, sin tocar la configuración principal (si `AllowOverride` lo permite) |

Diagnóstico sin tocar nada (lo primero al heredar un servidor):

```bash
apache2ctl -V | grep -iE "version|mpm|httpd_root|server_config_file"  # versión, MPM, rutas
apache2ctl -t -D DUMP_INCLUDES                                        # ficheros cargados, en orden
grep -rnE "KeepAliveTimeout|MaxRequestWorkers" /etc/apache2/          # fichero y línea de cada directiva
```

## Ejemplo mínimo

```bash
grep -n "Include" /etc/apache2/apache2.conf
```

```text
IncludeOptional mods-enabled/*.load
IncludeOptional mods-enabled/*.conf
Include ports.conf
IncludeOptional conf-enabled/*.conf
IncludeOptional sites-enabled/*.conf
```

Cómo verificarlo: `DUMP_INCLUDES` lista los mismos ficheros en el orden real de carga; lo que no está en `*-enabled` no aparece.

## Errores encontrados

- Buscar una directiva solo en `apache2.conf`: puede estar en un sitio, en un `mods-available/*.conf` o en `conf-available/`. `grep -rn` lo dice en un segundo.
- Una misma directiva en varios ficheros (como `MaxRequestWorkers` en los tres `mpm_*.conf`): solo cuenta la del módulo cargado (`<IfModule ...>`).
- Escribir una directiva en un contexto que no admite: `configtest` falla con `... not allowed here`.

## Cuándo usarlo frente a alternativas

- **Configuración del sitio frente a `.htaccess`:** en el `<VirtualHost>` o `<Directory>` si se tiene acceso al servidor (se lee una vez); `.htaccess` cuando no (alojamiento compartido), a costa de leerlo en cada petición. Ubuntu lo deja desactivado con `AllowOverride None`.

## Preguntas de repaso
¿Qué es una directiva de Apache?;;Una línea de configuración, con nombre y valores, que controla un aspecto concreto del servidor.
Cuatro contextos donde puede escribirse una directiva;;Global, `<VirtualHost>`, `<Directory>` y `.htaccess`.
Comando que lista todos los ficheros de configuración que carga Apache, en orden;;`apache2ctl -t -D DUMP_INCLUDES`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Directivas-Basicas|Directivas básicas]]: las de identidad, red y contenido
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso|Control de acceso]]: `<Directory>`, `<Location>` y `<Files>`
