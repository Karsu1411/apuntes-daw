---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Con mod_ssl, un VirtualHost *:443 con SSLEngine, SSLCertificateFile y SSLCertificateKeyFile sirve HTTPS; el sitio del 80 solo redirige con Redirect permanent y SSLProtocol deja solo TLS 1.2 y 1.3"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 7 «HTTPS y certificados»"
aliases: ["mod_ssl y VirtualHost 443 (Apache)"]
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

# HTTPS en Apache

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Para servir HTTPS, Apache necesita el módulo **`ssl`** y un sitio en el **puerto 443** que active TLS con su certificado y su clave. El sitio del puerto 80 deja de servir contenido y solo **redirige** al 443 con un 301. Después se limita el protocolo a versiones seguras.

## Sintaxis

```apache
# /etc/apache2/sites-available/tienda.conf
<VirtualHost *:80>
    ServerName tienda.test
    ServerAlias www.tienda.test
    Redirect permanent / https://tienda.test/   # sin DocumentRoot: solo redirige, conserva la ruta
</VirtualHost>

<VirtualHost *:443>
    ServerName tienda.test
    ServerAlias www.tienda.test
    DocumentRoot /var/www/tienda
    SSLEngine on
    SSLCertificateFile    /etc/ssl/certs/tienda.crt     # o el fullchain si hay intermedios
    SSLCertificateKeyFile /etc/ssl/private/tienda.key
</VirtualHost>
```

```apache
SSLProtocol -all +TLSv1.2 +TLSv1.3    # Ubuntu ya la define: grep -rn "SSLProtocol" /etc/apache2/
```

## Ejemplo mínimo

```bash
sudo a2enmod ssl
sudo apache2ctl configtest && sudo systemctl restart apache2     # módulo nuevo: restart
curl -I http://tienda.test/                                     # 301 · Location: https://tienda.test/
curl -I --cacert /etc/ssl/certs/tienda.crt https://tienda.test/ # 200, confiando en nuestro certificado como CA
openssl s_client -connect localhost:443 -servername tienda.test < /dev/null 2>&1 | grep -i "protocol"
```

Cómo verificarlo: el 80 responde 301 con `Location` en `https`; el 443, 200 con `--cacert` (o `-k`, que desactiva la verificación); `s_client` dice qué versión de TLS se ha negociado. Con `ufw`, `sudo ufw allow 'Apache Full'`.

## Errores encontrados

- `curl` contra un certificado autofirmado sin `--cacert` ni `-k`: no lo verifica y no hay respuesta (código `000` con `-w`).
- `-servername` olvidado en `s_client`: Apache no sabe qué certificado dar si hay varios sitios.
- `reload` justo después de `a2enmod ssl`: hace falta `restart`.
- Tocar `SSLCipherSuite` a mano: delicado; los valores de Ubuntu son razonables (si hiciera falta, Mozilla SSL Configuration Generator).
- Usar `mod_rewrite` para la redirección a HTTPS: `Redirect` (módulo `alias`) basta.

## Cuándo usarlo frente a alternativas

- **Redirigir el 80 frente a cerrarlo:** redirigir, para que quien escriba la URL sin `https` llegue; HSTS evita incluso esa primera petición en claro ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Cabeceras-De-Seguridad|Cabeceras de seguridad]]).
- **`--cacert` frente a `-k` en pruebas:** `--cacert` comprueba el certificado de verdad (nombre y fechas); `-k` lo salta todo.

## Preguntas de repaso
Las tres directivas mínimas de un `<VirtualHost *:443>` en Apache;;`SSLEngine on`, `SSLCertificateFile` (certificado o fullchain) y `SSLCertificateKeyFile` (clave privada).
¿Cómo se redirige todo un sitio de HTTP a HTTPS en Apache?;;En el `<VirtualHost *:80>`, `Redirect permanent / https://dominio/` (conserva la ruta).
¿Qué protocolos se dejan con `SSLProtocol` y cómo se escribe?;;Solo TLS 1.2 y 1.3: `SSLProtocol -all +TLSv1.2 +TLSv1.3`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Certificados-Digitales|Certificados digitales]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Cabeceras-De-Seguridad|Cabeceras de seguridad]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Redirecciones|Redirecciones]]
