---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Un certificado une una clave pública con un dominio (SAN) y lo firma una CA; el navegador comprueba CA de confianza, nombre y fechas, y el servidor debe enviar los intermedios; en el aula, autofirmado con openssl"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 7 «HTTPS y certificados»"
aliases: ["Certificados TLS (OpenSSL)"]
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

# Certificados digitales

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Un **certificado digital** une una **clave pública** con una identidad (un dominio) y lleva la **firma de una CA** (Autoridad de Certificación) en la que confía el cliente. La **clave privada** no va en el certificado: se queda en el servidor. Al conectar, el navegador comprueba tres cosas: que lo firma una CA de confianza, que el nombre pedido está en el certificado y que no ha caducado; si falla una, muestra una advertencia.

## Sintaxis

Qué contiene: sujeto, **SAN** (*Subject Alternative Name*, la lista de nombres válidos; es lo único que miran los navegadores actuales), clave pública, emisor, fechas de validez y firma.

| Clasificación | Tipos |
|---|---|
| Por validación | DV (controla el dominio; la mayoría), OV (además, la organización existe), EV (verificación exhaustiva; casi en desuso) |
| Por nombres | Un dominio · multidominio (varios SAN) · comodín `*.tienda.test` (un nivel de subdominios) |

Cadena de confianza: `raíz (en el navegador) → intermedio → certificado del sitio`. El servidor envía el del sitio con los intermedios (*fullchain*). Formato habitual **PEM** (`-----BEGIN CERTIFICATE-----`), con extensiones `.pem`, `.crt`, `.key`.

```bash
openssl x509 -in tienda.crt -noout -subject -issuer -dates -ext subjectAltName      # leer un fichero
openssl s_client -connect sitio:443 -servername sitio < /dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates   # el que da un servidor
```

## Ejemplo mínimo

Autofirmado para el aula (`tienda.test` no existe, ninguna CA pública lo firmaría):

```bash
sudo openssl req -x509 -nodes -newkey rsa:2048 -days 365 \
  -keyout /etc/ssl/private/tienda.key \
  -out /etc/ssl/certs/tienda.crt \
  -subj "/CN=tienda.test" \
  -addext "subjectAltName=DNS:tienda.test,DNS:www.tienda.test"
sudo chmod 600 /etc/ssl/private/tienda.key
openssl x509 -in /etc/ssl/certs/tienda.crt -noout -subject -issuer
```

| Opción | Para qué |
|---|---|
| `-x509` | Certificado autofirmado directamente, no una petición (CSR) para una CA |
| `-nodes` | Clave sin contraseña (si no, Apache la pediría en cada arranque) |
| `-newkey rsa:2048` | Clave nueva de 2048 bits a la vez |
| `-days 365` | Validez |
| `-keyout` / `-out` | Ficheros de la clave y del certificado |
| `-subj` | Sujeto sin preguntas |
| `-addext "subjectAltName=..."` | Los SAN |

Cómo verificarlo: si sujeto y emisor coinciden, es autofirmado: ninguna CA responde por él.

## Errores encontrados

- Generar sin `-addext subjectAltName`: los navegadores no miran el sujeto y el nombre no cuadra.
- Clave privada legible por otros: `chmod 600`, y nunca en la documentación ni en Git.
- Servir solo el certificado del sitio sin los intermedios: cadena incompleta en algunos clientes.
- Usar el *snakeoil* de Ubuntu (`default-ssl.conf`) como si fuera del sitio: lleva el nombre del equipo, solo sirve para ver que HTTPS arranca.

## Cuándo usarlo frente a alternativas

- **Autofirmado frente a Let's Encrypt:** autofirmado para practicar o redes internas; para un sitio público, una CA reconocida. **Let's Encrypt** (gratuita, automatizada, protocolo **ACME**) valida con el reto **HTTP-01**: publica un valor en `/.well-known/acme-challenge/` y lo descarga desde internet por el 80. Exige dominio real que resuelva a la IP del servidor y el 80 abierto. Para comodín, reto **DNS-01** (registro `TXT`).

## Preguntas de repaso
¿Qué comprueba el navegador de un certificado al conectar?;;Que lo firma una CA de confianza, que el nombre pedido está en el certificado (SAN) y que no ha caducado.
¿Por qué el servidor tiene que enviar los certificados intermedios?;;Porque el navegador solo conoce la raíz; sin los intermedios la cadena queda incompleta.
¿Qué hacen `-x509` y `-nodes` en `openssl req`?;;`-x509` genera un certificado autofirmado en vez de una petición; `-nodes` deja la clave sin contraseña para que Apache arranque solo.
¿Cómo se reconoce un certificado autofirmado con `openssl x509`?;;El sujeto y el emisor son el mismo.
¿Qué necesita el reto HTTP-01 de Let's Encrypt?;;Un dominio real que resuelva a la IP del servidor y el puerto 80 accesible desde internet.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache|HTTPS en Apache]]: dónde se instalan
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01]]: qué aporta HTTPS
