---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Apache escribe un access log (una línea por petición, formato combined: IP, usuario, fecha, petición, código, bytes, Referer, User-Agent) y un error log (fecha, módulo:nivel, pid, cliente, código AH y mensaje)"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 8 «Gestión de logs»"
aliases: ["access.log y error.log (Apache)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, tema/linux, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Logs de Apache

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Un **log** es un registro cronológico de eventos. Apache escribe dos: el **access log**, una línea por petición atendida (qué se pidió y qué se contestó), y el **error log**, con problemas y eventos (arranques, errores de configuración, accesos denegados). Sirven para diagnosticar, vigilar la seguridad, medir rendimiento y entender el negocio.

## Sintaxis

| | Ubuntu | Imagen `httpd` |
|---|---|---|
| Accesos | `/var/log/apache2/access.log` | Salida estándar del contenedor |
| Errores | `/var/log/apache2/error.log` | Salida de errores del contenedor |
| Verlos en vivo | `sudo tail -f /var/log/apache2/access.log` | `docker logs -f apache-httpd` |

En Ubuntu, las peticiones a sitios virtuales sin log propio van a `other_vhosts_access.log`.

Línea de acceso (formato `combined`; `common` es lo mismo sin Referer ni User-Agent, y es el de la imagen `httpd`):

```text
192.168.1.50 - ana [13/Oct/2026:13:20:05 +0200] "GET /privado/ HTTP/1.1" 200 312 "-" "Mozilla/5.0 ..."
IP cliente   ¦ usuario  fecha y hora           línea de petición       código bytes Referer User-Agent
             campo heredado (casi siempre -)
```

Línea de error:

```text
[Tue Oct 13 13:21:10.123456 2026] [authz_core:error] [pid 1234:tid ...] [client 192.168.1.50:51234] AH01630: client denied by server configuration: /var/www/html/admin/
fecha (µs)                        módulo:nivel       proceso/hilo       cliente                    código    mensaje
```

## Ejemplo mínimo

```bash
sudo tail -f /var/log/apache2/access.log     # en una terminal
curl -s http://localhost/noexiste > /dev/null  # en otra: aparece la línea con 404
# Analizar en lugar de leer: cuántas respuestas de cada código
sudo awk '{print $9}' /var/log/apache2/access.log | sort | uniq -c | sort -rn
sudo grep -oE "AH[0-9]+" /var/log/apache2/error.log | sort | uniq -c
```

Cómo verificarlo: cada petición añade una línea; en `combined`, el campo 9 (separando por espacios) es el código de estado.

## Errores encontrados

- Buscar la petición de un sitio virtual en `access.log` y no encontrarla: está en su log propio o en `other_vhosts_access.log`.
- Leer a mano un log con millones de líneas: es Big Data (volumen, variedad, velocidad); hacen falta herramientas que recojan, centralicen, guarden, consulten y muestren en paneles.
- No buscar el código `AHxxxxx`: identifica el mensaje y se encuentra en la documentación.

## Cuándo usarlo frente a alternativas

- **access log frente a error log:** el access log para saber qué se pidió y con qué código; el error log para saber **por qué** (un 403 de permisos frente a uno de `Require`, un `MaxRequestWorkers` alcanzado, un módulo que falta).

## Preguntas de repaso
Diferencia entre access log y error log;;El access log tiene una línea por petición; el error log, problemas y eventos (arranques, errores, accesos denegados).
Campos de una línea de acceso en formato `combined`;;IP, campo heredado, usuario, fecha, línea de petición, código, bytes, Referer y User-Agent.
¿Dónde van los logs de la imagen `httpd`?;;A la salida del contenedor: accesos por la estándar, errores por la de errores (`docker logs`).
Comando para contar respuestas por código de estado en un access log combined;;`awk '{print $9}' access.log | sort | uniq -c | sort -rn`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Configuracion-De-Logs|Configuración de logs]]: directivas, formatos y rotación
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Usuario-De-Apache|Usuario de Apache]] y [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso|Control de acceso]]: los dos 403 que distingue el error log
