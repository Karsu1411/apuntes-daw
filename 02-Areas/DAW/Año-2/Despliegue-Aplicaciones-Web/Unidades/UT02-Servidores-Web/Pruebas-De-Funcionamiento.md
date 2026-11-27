---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Se prueba después de cada cambio y en orden: sintaxis, servicio, puertos, respuesta correcta, lo prohibido sigue prohibido y carga; con curl -s -o /dev/null -w y un plan escrito que se automatiza en un script"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 9 «Pruebas de funcionamiento»"
aliases: ["Plan de pruebas con curl (Apache)"]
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

# Pruebas de funcionamiento

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Que un servidor arranque no significa que funcione. Probar es comprobar que **hace lo que debe y no hace lo que no debe**, después de **cada** cambio (cambiando una sola cosa cada vez). Las pruebas siguen un orden, y si falla una no se pasa a la siguiente.

## Sintaxis

| # | Qué | Comando |
|---|---|---|
| 1 | Sintaxis | `sudo apache2ctl configtest` · `apache2ctl -M` · `apache2ctl -S` |
| 2 | Servicio en marcha | `systemctl is-active apache2` · `systemctl status apache2` · `journalctl -xeu apache2` (Docker: `docker ps`, `docker logs --tail 20`) |
| 3 | Escucha en los puertos | `sudo ss -tlnp \| grep -E ':80\|:443'` · `sudo ufw status` (Docker: columna `PORTS`) |
| 4 | Responde bien | `curl -I` · `curl -v` · `curl -s -o /dev/null -w "%{http_code}\n" URL` |
| 5 | Lo prohibido sigue prohibido | 401 sin credenciales o con malas, 403 en `.git` y carpetas sin índice |
| 6 | Aguanta la carga | [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Carga\|ab]] |

Recetas de `curl`:

```bash
curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" http://tienda.test/   # 301 -> https://...
curl -H "Host: blog.test" http://localhost/                                      # sitio por nombre
curl --resolve tienda.test:443:127.0.0.1 --cacert /etc/ssl/certs/tienda.crt https://tienda.test/   # HTTPS sin tocar /etc/hosts
curl -s -o /dev/null -w "conexión: %{time_connect}s\nprimer byte: %{time_starttransfer}s\ntotal: %{time_total}s\n" http://localhost/
```

## Ejemplo mínimo

Plan automatizado (esqueleto del script del libro):

```bash
#!/bin/bash
fallos=0
codigo() { curl -s -o /dev/null -w "%{http_code}" "$@"; }
comprobar() {
  if [ "$3" = "$2" ]; then echo "OK     $1"
  else echo "FALLO  $1 (esperado $2, obtenido $3)"; fallos=$((fallos + 1)); fi
}
comprobar "La raíz responde"              200 "$(codigo http://localhost/)"
comprobar "Una ruta inexistente da 404"   404 "$(codigo http://localhost/noexiste)"
comprobar ".git no se publica"            403 "$(codigo http://localhost/.git/config)"
[ "$fallos" -eq 0 ] && echo "Todas correctas" || { echo "Fallidas: $fallos"; exit 1; }
```

Cómo verificarlo: `chmod +x pruebas.sh && ./pruebas.sh`; todas en `OK` y código de salida 0 (`echo $?`).

## Errores encontrados

- Probar solo lo que debe funcionar: falta comprobar que los demás **no** entran.
- `curl` devuelve `000`: no es un código HTTP; no hubo conexión o falló el certificado. El problema está antes de la aplicación.
- `-H "Host: ..."` con HTTPS: el nombre tiene que coincidir con el certificado; para eso, `--resolve`.
- Activo pero no escucha donde se espera: `ss -tlnp`; y si no se llega desde fuera, el cortafuegos o el puerto no publicado en Docker.

## Cuándo usarlo frente a alternativas

- **`curl` frente al navegador:** `curl` no oculta redirecciones, cabeceras ni caché; el navegador (pestaña Network) lo enseña de forma visual.
- **Plan escrito y script frente a probar a mano:** con diez comprobaciones por cambio, a mano se acaba haciendo mal; el script las repite igual cada vez (también hay versión en Python con `requests`).

## Preguntas de repaso
¿En qué orden se prueba un servidor web?;;Sintaxis, servicio en marcha, puertos, respuesta correcta, lo prohibido sigue prohibido y carga.
Comando de `curl` que muestra solo el código de estado;;`curl -s -o /dev/null -w "%{http_code}\n" URL`.
¿Qué significa un código `000` en `curl`?;;Que no hubo respuesta HTTP: falló la conexión o el certificado.
¿Qué opción de `curl` prueba un sitio HTTPS por nombre sin tocar `/etc/hosts`?;;`--resolve nombre:443:127.0.0.1`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Carga|Pruebas de carga]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Aplicar-Cambios-De-Configuracion|Aplicar cambios de configuración]]: la prueba 1
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Documentacion-Del-Servidor|Documentación del servidor]]: el plan de pruebas va en ella
