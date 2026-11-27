---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Rutina segura: editar, apache2ctl configtest (httpd -t en Docker) y solo con Syntax OK aplicar; reload si solo cambian directivas, restart si se carga un módulo o cambia el MPM"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 2 y 3"
aliases: ["Aplicar cambios de configuración (Apache)"]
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

# Aplicar cambios de configuración

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Un error de sintaxis aplicado con `restart` puede dejar Apache sin arrancar y el sitio caído. Por eso cada cambio sigue la misma rutina: **editar → comprobar la sintaxis → aplicar**. `reload` relee la configuración sin cortar conexiones; `restart` para y arranca, cortándolas.

## Sintaxis

| Paso | Ubuntu | Imagen `httpd` |
|---|---|---|
| Comprobar | `sudo apache2ctl configtest` (= `apache2ctl -t`) | `docker exec apache-httpd httpd -t` |
| Aplicar solo directivas | `sudo systemctl reload apache2` | `docker restart apache-httpd` |
| Tras cargar un módulo o cambiar el MPM | `sudo systemctl restart apache2` | `docker restart apache-httpd` |
| Sin systemd (WSL) | `sudo service apache2 reload` / `restart` | — |

## Ejemplo mínimo

Quitar el aviso `AH00558` (Apache no sabe su nombre):

```bash
echo "ServerName localhost" | sudo tee /etc/apache2/conf-available/servername.conf
sudo a2enconf servername
sudo apache2ctl configtest     # Syntax OK, ya sin AH00558
sudo systemctl reload apache2
```

Cómo verificarlo: `configtest` termina en `Syntax OK`. Si da `Action 'configtest' failed`, no se aplica nada y Apache sigue con la configuración anterior: la web no se cae.

## Errores encontrados

- `AH00558: Could not reliably determine the server's fully qualified domain name`: aviso inofensivo; se quita con `ServerName localhost` global.
- `restart` sin comprobar con un error en la configuración: Apache no vuelve a arrancar.
- `reload` tras `a2enmod`: el módulo no queda cargado del todo; `a2enmod` pide `restart`.
- Cambiar cinco cosas a la vez: si algo falla no se sabe cuál fue. Una cada vez.

## Cuándo usarlo frente a alternativas

- **`reload` frente a `restart`:** `reload` siempre que solo cambien directivas con los módulos ya cargados; `restart` al cargar o quitar un módulo y al cambiar de MPM (ahí `reload` no basta).
- **Comprobar en Docker sin tocar el contenedor en marcha:** `docker run --rm -v "$PWD/my-httpd.conf":/usr/local/apache2/conf/httpd.conf:ro httpd:2.4 httpd -t`.

## Preguntas de repaso
Diferencia entre `systemctl restart` y `reload` en Apache;;`restart` para y arranca cortando conexiones; `reload` relee la configuración sin cortarlas.
¿Qué se ejecuta antes de aplicar un cambio de configuración, en Ubuntu y en Docker?;;`apache2ctl configtest` (en Docker, `httpd -t`); solo con `Syntax OK` se aplica.
¿Cuándo hace falta `restart` y no basta `reload`?;;Al cargar o quitar un módulo y al cambiar de MPM.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Ubuntu|Apache en Ubuntu]] y [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Docker|Apache en Docker]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Funcionamiento|Pruebas de funcionamiento]]: la sintaxis es la primera prueba
