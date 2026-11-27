---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Con mod_headers, Header always set añade HSTS, nosniff, X-Frame-Options y Referrer-Policy; ServerTokens Prod y ServerSignature Off ocultan la versión de Apache"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 7 «Asegurar la comunicación»"
aliases: ["HSTS y ServerTokens (Apache)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, tema/seguridad, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Cabeceras de seguridad y no revelar información

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Tener HTTPS no basta: hay cabeceras de respuesta que piden al navegador ser más estricto, y directivas que evitan regalar información sobre el servidor. Las cabeceras se añaden con `Header always set`, del módulo **`headers`**.

## Sintaxis

```apache
# dentro del <VirtualHost *:443>
Header always set Strict-Transport-Security "max-age=300"
Header always set X-Content-Type-Options "nosniff"
Header always set X-Frame-Options "SAMEORIGIN"
Header always set Referrer-Policy "strict-origin-when-cross-origin"

# /etc/apache2/conf-available/security.conf
ServerTokens Prod      # Server: Apache, sin versión ni sistema
ServerSignature Off    # sin la línea de versión en las páginas de error
```

| Cabecera o directiva | Protege de |
|---|---|
| `Strict-Transport-Security` (HSTS) | Que una visita vaya por HTTP: durante `max-age` segundos el navegador solo usa HTTPS con ese sitio |
| `X-Content-Type-Options: nosniff` | Que el navegador adivine el tipo de un fichero y lo trate distinto de su `Content-Type` |
| `X-Frame-Options: SAMEORIGIN` | Que otra web incruste la nuestra en un marco para engañar al usuario |
| `Referrer-Policy` | Enviar de más sobre la página de origen al seguir un enlace |
| `ServerTokens Prod` · `ServerSignature Off` | Revelar software y versión a quien busca vulnerabilidades |

## Ejemplo mínimo

```bash
sudo a2enmod headers
sudo apache2ctl configtest && sudo systemctl restart apache2
curl -skI https://tienda.test/ | grep -iE "^server|strict-transport|x-content-type|x-frame|referrer"
```

```text
Server: Apache
Strict-Transport-Security: max-age=300
X-Content-Type-Options: nosniff
X-Frame-Options: SAMEORIGIN
Referrer-Policy: strict-origin-when-cross-origin
```

Cómo verificarlo: las cabeceras aparecen en la respuesta y `Server` ya no lleva versión.

## Errores encontrados

- HSTS con `max-age` de un año desde el primer día: si el certificado falla, el navegador no deja saltarse el aviso y no se puede volver a HTTP hasta que caduque. Se empieza con 300 y se sube a `31536000` cuando todo está estable.
- Configurar `Content-Security-Policy` a ciegas desde el servidor: depende de la aplicación y rompe webs con facilidad.

## Cuándo usarlo frente a alternativas

- **HSTS frente a solo redirigir:** la redirección deja la primera petición en claro; HSTS hace que el navegador ni la intente.
- **`always set` frente a `set`:** `always` añade la cabecera también en respuestas de error.

## Preguntas de repaso
HSTS;;;Cabecera `Strict-Transport-Security` que obliga al navegador a usar solo HTTPS con ese sitio durante `max-age` segundos.
¿Por qué se prueba HSTS con un `max-age` pequeño?;;Porque es difícil de deshacer: mientras dure, el navegador no entra por HTTP ni deja saltarse un certificado roto.
¿Cómo se oculta la versión de Apache en las respuestas?;;`ServerTokens Prod` (cabecera `Server: Apache`) y `ServerSignature Off` (páginas de error).
¿De qué protege `X-Frame-Options: SAMEORIGIN`?;;De que otra web incruste la nuestra en un marco para engañar al usuario (clickjacking).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache|HTTPS en Apache]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Listado-De-Carpetas|Listado de carpetas]]: `Options -Indexes`, parte del mismo endurecimiento
