---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Un VirtualHost define un sitio independiente en el mismo Apache; por nombre (lo habitual) se elige por IP y puerto y luego por la cabecera Host, y si nada coincide responde el primer sitio"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 5 «Sitios virtuales»"
aliases: ["VirtualHost (Apache)"]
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

# Sitios virtuales

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Un **sitio virtual** es un bloque `<VirtualHost>` que define un sitio web independiente (nombre, carpeta, reglas, logs) dentro del mismo Apache. Así una sola máquina con una IP aloja muchas webs. Apache elige el sitio en dos pasos: primero la **IP y el puerto** de llegada; si hay varios sitios ahí, compara la **cabecera `Host`** con `ServerName` y `ServerAlias`. Si ninguno coincide, responde el **primero** definido para esa IP y puerto (el sitio por defecto).

## Sintaxis

```apache
# /etc/apache2/sites-available/tienda.conf
<VirtualHost *:80>                   # * = cualquier IP del servidor; puerto 80
    ServerName tienda.test           # el que se compara con Host
    ServerAlias www.tienda.test      # nombres alternativos
    DocumentRoot /var/www/tienda
    ErrorLog ${APACHE_LOG_DIR}/tienda-error.log
    CustomLog ${APACHE_LOG_DIR}/tienda-access.log combined
</VirtualHost>
```

| Tipo | Se distingue por | Necesita |
|---|---|---|
| Por nombre | Cabecera `Host` | Nada especial; el habitual |
| Por puerto | `<VirtualHost *:8081>` | `Listen 8081` en `ports.conf` |
| Por IP | `<VirtualHost 192.168.1.10:80>` | Varias IP en la máquina; hoy poco usado |

```bash
sudo a2ensite tienda blog      # enlaces en sites-enabled
sudo a2dissite 000-default
a2query -s                     # sitios activos
sudo apache2ctl -S             # cómo los ha interpretado y cuál es el de por defecto
echo "127.0.0.1 tienda.test www.tienda.test blog.test" | sudo tee -a /etc/hosts
```

## Ejemplo mínimo

```bash
sudo mkdir -p /var/www/tienda /var/www/blog
echo "<h1>Tienda</h1>" | sudo tee /var/www/tienda/index.html
echo "<h1>Blog</h1>" | sudo tee /var/www/blog/index.html
# tienda.conf como arriba; blog.conf con ServerName blog.test y DocumentRoot /var/www/blog
sudo a2ensite tienda blog && sudo apache2ctl configtest && sudo systemctl reload apache2
curl -H "Host: tienda.test" http://localhost   # Tienda
curl -H "Host: blog.test" http://localhost     # Blog
curl -H "Host: otro.test" http://localhost     # página de 000-default: el primero por orden alfabético
```

Cómo verificarlo: misma IP y puerto, solo cambia `Host`, y cambia el sitio. `apache2ctl -S` muestra cada sitio con su fichero y línea, y el `default server`.

## Errores encontrados

- Un sitio "no responde" y sale otro: el `ServerName` no coincide con el `Host` pedido y contesta el sitio por defecto. Primer paso: `apache2ctl -S`.
- Olvidar `a2ensite` tras crear el fichero en `sites-available`.
- El nombre no resuelve en el navegador: falta la línea en `/etc/hosts` (en Windows, `C:\Windows\System32\drivers\etc\hosts` como administrador). Con `curl -H "Host: ..."` no hace falta.
- `tee` sin `-a` sobre `/etc/hosts`: sobrescribe el fichero entero.
- Inventar dominios `.com` o `.es` para pruebas: pueden ser de alguien; se usa `.test`, reservado.

## Cuándo usarlo frente a alternativas

- **Por nombre frente a por puerto o IP:** por nombre casi siempre; por puerto para servicios internos o de administración que no deben ir por el 80.
- **Sitio por defecto con contenido frente a vacío:** en producción, uno vacío o que devuelva error, para que un dominio cualquiera apuntado a la IP no vea una aplicación interna.

## Preguntas de repaso
¿Cómo decide Apache qué sitio virtual por nombre responde?;;Por IP y puerto; entre los que coinciden, por la cabecera `Host` frente a `ServerName`/`ServerAlias`; si ninguno coincide, el primero.
¿Por qué `000-default.conf` empieza por ceros?;;Los sitios de `sites-enabled` se leen por orden alfabético y el primero es el sitio por defecto.
¿Qué comando muestra cómo ha interpretado Apache los sitios virtuales?;;`apache2ctl -S` (en Docker, `httpd -S`).
Comando para probar un sitio por nombre sin tocar `/etc/hosts`;;`curl -H "Host: tienda.test" http://localhost`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Directivas-Basicas|Directivas básicas]]: `ServerName`, `DocumentRoot`, `Listen`
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Configuracion-De-Logs|Configuración de logs]]: un registro por sitio
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache|HTTPS en Apache]]: el mismo sitio en el 443
