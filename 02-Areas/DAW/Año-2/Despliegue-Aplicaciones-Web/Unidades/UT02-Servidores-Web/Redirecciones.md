---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Redirect (módulo alias, ya cargado) manda una ruta a otra URL con 301 o 302 conservando el resto de la ruta; RewriteRule (mod_rewrite) hace lo mismo con expresiones regulares y más control"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 4 y 7"
aliases: ["Redirect y RewriteRule (Apache)"]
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

# Redirecciones (Redirect y mod_rewrite)

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Una **redirección** responde con un 301 (permanente) o 302 (temporal) y una cabecera `Location` con la nueva URL; el cliente vuelve a pedir allí. Apache tiene dos formas: **`Redirect`** (módulo `alias`, cargado de serie), para casos simples, y **`RewriteRule`** (`mod_rewrite`, hay que activarlo), con expresiones regulares.

## Sintaxis

```apache
Redirect permanent / https://tienda.test/       # 301; /oferta acaba en https://tienda.test/oferta

RewriteEngine On
RewriteRule ^/antigua$ /nueva [R=301,L]          # ^ y $: la ruta exacta; R=301 redirige; L: última regla
```

| Flag | Significado |
|---|---|
| `R=301` / `R=302` | Redirección permanente / temporal (sin `R`, reescritura interna invisible para el cliente) |
| `L` | No aplicar más reglas después de esta |

## Ejemplo mínimo

```bash
echo "<h1>Página nueva</h1>" | sudo tee /var/www/html/nueva
printf 'RewriteEngine On\nRewriteRule ^/antigua$ /nueva [R=301,L]\n' | sudo tee /etc/apache2/conf-available/redireccion.conf
sudo a2enconf redireccion
sudo apache2ctl configtest            # falla: Invalid command 'RewriteEngine'
sudo a2enmod rewrite
sudo apache2ctl configtest && sudo systemctl restart apache2
curl -IL http://localhost/antigua     # 301 + Location: http://localhost/nueva, y después 200
```

Cómo verificarlo: `curl -I` enseña el 301 y `Location`; con `-L` sigue hasta el destino; `curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" URL` lo da en una línea. Deshacer: `a2disconf redireccion`, `a2dismod rewrite`, `restart`.

## Errores encontrados

- Escribir `RewriteEngine` sin el módulo cargado: `AH00526 ... Invalid command`. El `configtest` lo detecta antes de romper nada.
- Usar `mod_rewrite` para redirigir HTTP a HTTPS: basta `Redirect permanent`, que no necesita módulos extra.
- Probar redirecciones en el navegador: guarda en caché los 301; `curl` no oculta nada.

## Cuándo usarlo frente a alternativas

- **`Redirect` frente a `RewriteRule`:** `Redirect` para mandar una ruta (y todo lo que cuelga) a otra URL; `RewriteRule` cuando hace falta una expresión regular, condiciones o una reescritura interna.
- **301 frente a 302:** 301 si el cambio es definitivo (los buscadores actualizan la URL y los navegadores lo recuerdan); 302 si es temporal.

## Preguntas de repaso
¿Qué hace `RewriteRule ^/antigua$ /nueva [R=301,L]`?;;Redirige con un 301 la ruta exacta `/antigua` a `/nueva`, y `L` hace que no se apliquen más reglas.
¿Qué módulo hace falta para `Redirect` y cuál para `RewriteRule`?;;`Redirect`: `alias`, ya cargado. `RewriteRule`: `mod_rewrite`, hay que activarlo.
¿Qué hace `curl -IL`?;;Pide solo cabeceras (`-I`) y sigue las redirecciones (`-L`) hasta el destino final.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Modulos-De-Apache|Módulos de Apache]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache|HTTPS en Apache]]: redirigir el 80 al 443
