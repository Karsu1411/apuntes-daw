---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Paquete apache2: servicio con systemctl, configuración en /etc/apache2 repartida en *-available y *-enabled (enlaces), contenido en /var/www/html y logs en /var/log/apache2"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 2 «Instalación y configuración básica»"
aliases: ["Apache en Ubuntu (Apache)"]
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

# Apache en Ubuntu

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

En Ubuntu, Apache se instala como paquete `apache2` y corre como **servicio del sistema**, controlado con `systemctl`. Su configuración vive en `/etc/apache2/` y está repartida en ficheros: lo que se activa (módulos, sitios, fragmentos de configuración) son **enlaces simbólicos** de `*-enabled` a `*-available`.

## Sintaxis

```bash
sudo apt update && sudo apt install apache2   # arranca solo al terminar
apache2 -v                                    # versión
sudo systemctl status|start|stop|restart|reload apache2
sudo systemctl enable|disable apache2         # arrancar o no al encender
```

| Ruta | Qué hay |
|---|---|
| `/etc/apache2/apache2.conf` | Fichero principal (casi todo son `Include`) |
| `/etc/apache2/ports.conf` | `Listen`: puertos |
| `mods-available/` · `mods-enabled/` | Módulos (`a2enmod`, `a2dismod`) |
| `sites-available/` · `sites-enabled/` | Sitios virtuales (`a2ensite`, `a2dissite`) |
| `conf-available/` · `conf-enabled/` | Fragmentos de configuración (`a2enconf`, `a2disconf`) |
| `/var/www/html/` | Contenido por defecto |
| `/var/log/apache2/` | `access.log`, `error.log`, `other_vhosts_access.log` |

## Ejemplo mínimo

```bash
echo "<h1>Mi página</h1>" | sudo tee /var/www/html/index.html
curl http://localhost            # se ve el cambio sin reiniciar: lo lee en cada petición
ls -l /etc/apache2/sites-enabled/ # 000-default.conf -> ../sites-available/000-default.conf
```

Cómo verificarlo: `ls -l` muestra la flecha `->` del enlace; `a2query -s` y `a2query -m` listan sitios y módulos activos.

## Errores encontrados

- Editar un fichero de `*-enabled` pensando que es una copia: es el mismo fichero (enlace) que en `*-available`.
- Crear un sitio o fragmento en `*-available` y olvidar activarlo: no se carga.
- No llegar desde otro equipo con `ufw` activo: `sudo ufw allow 'Apache'` (o `'Apache Full'` con el 443).
- `sudo echo "..." > /etc/...` falla por permisos: la redirección no lleva `sudo`; se usa `| sudo tee fichero`.

## Cuándo usarlo frente a alternativas

- **Ubuntu frente a la imagen `httpd`:** en Ubuntu, servicio permanente con las herramientas `a2*` y logs en ficheros; en Docker, sin instalar nada y desechable ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Docker|Apache en Docker]]). Es el mismo Apache con dos envoltorios.

## Preguntas de repaso
¿Qué hay en `sites-enabled` y `mods-enabled`?;;Solo enlaces simbólicos a `*-available`; activar es crear el enlace y desactivar, borrarlo.
¿En qué fichero de Ubuntu se definen los puertos de Apache?;;`/etc/apache2/ports.conf`, con `Listen`.
¿Dónde están el contenido y los logs por defecto de Apache en Ubuntu?;;Contenido en `/var/www/html`; logs en `/var/log/apache2/` (`access.log` y `error.log`).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Aplicar-Cambios-De-Configuracion|Aplicar cambios de configuración]]: `configtest`, `reload` y `restart`
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Modulos-De-Apache|Módulos de Apache]] y [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Sitios-Virtuales|Sitios virtuales]]: los otros pares `*-available` / `*-enabled`
