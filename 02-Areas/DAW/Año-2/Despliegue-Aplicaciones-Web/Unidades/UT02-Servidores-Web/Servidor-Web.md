---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Programa que escucha peticiones HTTP en el 80 y el 443, decide qué responder y devuelve código, cabeceras y cuerpo; en N capas es la primera pieza que toca cada petición"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 1 «Servidores web»"
aliases: ["Servidor web (Apache)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, tema/redes, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Servidor web

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Un **servidor web** es el programa (no la máquina) que escucha peticiones HTTP en un puerto, normalmente el 80 y el 443, decide qué responder y devuelve la respuesta con código de estado, cabeceras y cuerpo. En una arquitectura en N capas es lo primero que encuentra cada petición, y descarga a la aplicación de todo lo que no es lógica de negocio.

## Sintaxis

Dónde está en el recorrido y qué hace:

```text
Cliente ── Servidor web ── Servidor de aplicaciones ── Base de datos
```

| Tarea | Cómo lo hace Apache | Dónde se ve en la unidad |
|---|---|---|
| Servir lo estático (HTML, CSS, JS, imágenes) | `DocumentRoot` | [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Directivas-Basicas\|Directivas básicas]] |
| Reenviar lo dinámico (proxy inverso) | `mod_proxy` + `proxy_http` | Implantación de aplicaciones (aún no en el libro) |
| Cifrar con HTTPS | `mod_ssl` | [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache\|HTTPS en Apache]] |
| Alojar varios sitios en una IP | `<VirtualHost>` + cabecera `Host` | [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Sitios-Virtuales\|Sitios virtuales]] |
| Controlar el acceso | `Require`, autenticación | [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso\|Control de acceso]] |
| Registrar lo que pasa | access log y error log | [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Logs-De-Apache\|Logs de Apache]] |

## Ejemplo mínimo

```bash
curl -I http://localhost
```

```text
HTTP/1.1 200 OK
Server: Apache/2.4.xx (Ubuntu)
Content-Type: text/html
```

Cómo verificarlo: la línea de estado es el código, el resto son cabeceras; `Server` dice qué servidor web ha respondido (y su versión, que en producción se oculta: [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Cabeceras-De-Seguridad|Cabeceras de seguridad]]). Un 502 o un 504 los devuelve el servidor web cuando lo que falla es lo que tiene detrás.

## Errores encontrados

- Confundir "servidor web" como máquina con el programa: en el módulo, salvo que se diga otra cosa, es el programa.
- Pensar que un 502/504 es culpa del servidor web: es su forma de decir que el servidor de aplicaciones no respondió bien o a tiempo.

## Cuándo usarlo frente a alternativas

- **Servidor web delante frente a la aplicación sola:** el servidor web está especializado en ficheros, HTTPS, muchas conexiones y reglas de acceso; permite reiniciar la aplicación sin que el público lo note y poner varias detrás de una única entrada.
- **Apache frente a Nginx:**

| | Apache (1995, `httpd`) | Nginx (2004) |
|---|---|---|
| Conexiones | Proceso, hilo o eventos según el [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/MPM\|MPM]] | Orientado a eventos: pocos procesos, miles de conexiones |
| Configuración | Muy modular; admite `.htaccess` por carpeta | Centralizada; sin `.htaccess` |
| Uso típico | Alojamiento compartido, PHP | Proxy inverso, estático con mucho tráfico |

Es frecuente combinarlos: Nginx delante y Apache detrás.

## Preguntas de repaso
¿Qué es un servidor web?;;El programa que escucha peticiones HTTP (80 y 443), decide qué responder y devuelve código, cabeceras y cuerpo.
¿Qué tareas hace el servidor web en una arquitectura en N capas?;;Servir lo estático, reenviar lo dinámico (proxy inverso), cifrar con HTTPS, alojar varios sitios, controlar el acceso y registrar.
Diferencias entre Apache y Nginx;;Apache es muy modular y admite `.htaccess`; Nginx atiende muchas conexiones con pocos recursos (eventos) y se usa mucho como proxy inverso.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Ubuntu|Apache en Ubuntu]] y [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Docker|Apache en Docker]]: las dos formas de tenerlo
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01]]: HTTP, cabeceras y códigos de estado
