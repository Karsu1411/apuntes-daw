---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "ErrorLog y LogLevel controlan el registro de errores, LogFormat define formatos con marcas % y CustomLog el de accesos; cada sitio puede tener los suyos, y logrotate los rota para no llenar el disco"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 8 «Gestión de logs»"
aliases: ["LogFormat, CustomLog y logrotate (Apache)"]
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

# Configuración de logs y rotación

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Cuatro directivas controlan los logs: **`ErrorLog`** (dónde van los errores), **`LogLevel`** (cuánto detalle), **`LogFormat`** (un formato con nombre) y **`CustomLog`** (dónde va el registro de accesos y con qué formato). Como los logs solo crecen, se **rotan**: cada cierto tiempo se cierra el fichero, se renombra, se comprime y se empieza otro; los más viejos se borran.

## Sintaxis

`LogLevel`, de más a menos grave: `emerg`, `alert`, `crit`, `error`, `warn` (por defecto), `notice`, `info`, `debug`, y `trace1` a `trace8`. Cada nivel incluye los más graves.

```apache
LogLevel warn ssl:info rewrite:trace3      # más detalle solo en esos módulos
LogFormat "%h %l %u %t \"%r\" %>s %b %D" con_tiempo
CustomLog ${APACHE_LOG_DIR}/access.log con_tiempo

<VirtualHost *:80>
    ServerName tienda.test
    ErrorLog ${APACHE_LOG_DIR}/tienda-error.log
    CustomLog ${APACHE_LOG_DIR}/tienda-access.log combined
</VirtualHost>
```

| Marca | Significado |
|---|---|
| `%h` | IP del cliente |
| `%u` | Usuario autenticado |
| `%t` | Fecha y hora |
| `%r` | Línea de petición |
| `%>s` | Código de estado final |
| `%b` | Bytes enviados |
| `%D` | Tiempo de respuesta en microsegundos |
| `%{Cabecera}i` | Una cabecera de la petición |

```text
# /etc/logrotate.d/apache2 (parecido)
/var/log/apache2/*.log {
    daily               # cada día
    rotate 14           # conserva 14 antiguos
    compress
    delaycompress       # el más reciente sin comprimir
    missingok
    notifempty
    create 640 root adm
    sharedscripts
    postrotate
        systemctl reload apache2 > /dev/null   # para que abra el fichero nuevo
    endscript
}
```

## Ejemplo mínimo

```bash
# en el sitio: CustomLog ${APACHE_LOG_DIR}/tienda-access.log con_tiempo (con el LogFormat de arriba en conf-available)
sudo apache2ctl configtest && sudo systemctl reload apache2
curl -s -H "Host: tienda.test" http://localhost/ > /dev/null
sudo tail -n 1 /var/log/apache2/tienda-access.log   # termina con el tiempo en µs (%D)
sudo logrotate -d /etc/logrotate.d/apache2          # simula la rotación sin hacerla
```

Cómo verificarlo: la línea nueva tiene el último campo numérico (`%D`); `logrotate -d` dice qué ficheros rotaría.

## Errores encontrados

- Dejar `LogLevel debug` o `trace` de forma permanente: el log crece muy rápido y ralentiza; se sube para investigar y se baja.
- `${APACHE_LOG_DIR}` en la imagen `httpd`: no existe; rutas completas.
- Olvidar el `postrotate` con `reload`: Apache sigue escribiendo en el fichero viejo (renombrado).

## Cuándo usarlo frente a alternativas

- **Un log por sitio frente a uno común:** uno por sitio para separar el tráfico de cada web; el común solo con un servidor de un sitio.
- **Texto frente a formato estructurado (JSON):** las herramientas de análisis leen mejor JSON, y `LogFormat` puede generarlo.

## Preguntas de repaso
Las cuatro directivas que controlan los logs de Apache;;`ErrorLog`, `LogLevel`, `LogFormat` y `CustomLog`.
¿Qué marca de `LogFormat` añade el tiempo de respuesta?;;`%D`, en microsegundos.
¿Para qué sirve logrotate y por qué recarga Apache al terminar?;;Rota los logs (renombra, comprime, borra los viejos) para no llenar el disco; recarga para que Apache abra el fichero nuevo.
Nivel de `LogLevel` por defecto y cómo subir el detalle de un solo módulo;;`warn`; por ejemplo `LogLevel warn ssl:info`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Logs-De-Apache|Logs de Apache]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Sitios-Virtuales|Sitios virtuales]]
