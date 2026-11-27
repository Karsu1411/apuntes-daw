---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Apache pide usuario y contraseña con un 401 y WWW-Authenticate; las credenciales se guardan con htpasswd (hash bcrypt) fuera del contenido y viajan en Base64, así que solo sobre HTTPS"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 6 «Autenticación y control de acceso»"
aliases: ["AuthType Basic y htpasswd (Apache)"]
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

# Autenticación básica

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

La **autenticación básica HTTP** es la más sencilla: el servidor responde **401** con `WWW-Authenticate`, el navegador pide usuario y contraseña, y los reenvía en la cabecera `Authorization: Basic ...` en **cada petición**. Esa cabecera es solo **Base64** (codificación, no cifrado): sin HTTPS, cualquiera que vea el tráfico lee la contraseña.

## Sintaxis

```bash
sudo htpasswd -cB /etc/apache2/.htpasswd ana   # -c crea el fichero (solo el primero); -B hash bcrypt
sudo htpasswd -B /etc/apache2/.htpasswd luis   # siguientes usuarios, sin -c
sudo chown root:www-data /etc/apache2/.htpasswd
sudo chmod 640 /etc/apache2/.htpasswd          # root lee y escribe, Apache solo lee, el resto nada
```

```apache
<Directory /var/www/html/privado>
    AuthType Basic
    AuthName "Zona privada"                 # nombre de la zona (realm) que ve el usuario
    AuthUserFile /etc/apache2/.htpasswd
    Require valid-user                      # o: Require user ana · Require group admins
</Directory>
# Grupos: AuthGroupFile /etc/apache2/.htgroups con líneas "admins: ana" (módulo authz_groupfile)
```

## Ejemplo mínimo

```bash
curl -I http://localhost/privado/                      # 401 · WWW-Authenticate: Basic realm="Zona privada"
curl -s -o /dev/null -w "%{http_code}\n" -u ana:clave http://localhost/privado/   # 200
curl -s -o /dev/null -w "%{http_code}\n" -u ana:mal http://localhost/privado/     # 401
curl -v -u ana:clave http://localhost/privado/ 2>&1 | grep -i authorization       # Authorization: Basic YW5hOmNsYXZl
echo YW5hOmNsYXZl | base64 -d                          # ana:clave
```

Cómo verificarlo: 401 sin credenciales y con credenciales malas, 200 con las buenas; el access log muestra el usuario en el tercer campo.

## Errores encontrados

- Repetir `-c` con el segundo usuario: sobrescribe el fichero y borra a los anteriores.
- Dejar el `.htpasswd` dentro del `DocumentRoot`: se podría descargar. Va fuera (`/etc/apache2/`), `640` y legible por Apache.
- Usarla sobre HTTP: usuario y contraseña viajan legibles en cada petición.
- `Require group` sin `authz_groupfile` activo: Apache no reconoce la directiva.
- Pensar que en el fichero está la contraseña: guarda un hash (aun así se protege).

## Cuándo usarlo frente a alternativas

- **Básica frente al login de la aplicación:** la básica protege una zona entera del servidor (panel interno, web en pruebas, algo sin login propio); las aplicaciones con usuarios reales gestionan su propia sesión.
- **Frente a otras:** Digest (`mod_auth_digest`, anticuada), un directorio LDAP (unidad de autenticación centralizada) o federada (OAuth2, OpenID Connect) con módulos externos.
- **Mezclar IP y usuario:** `<RequireAny>` con `Require ip 192.168.1.0/24` y `Require valid-user`: la oficina entra sin contraseña y el resto se identifica.

## Preguntas de repaso
¿Por qué la autenticación básica solo debe usarse sobre HTTPS?;;Porque usuario y contraseña viajan en Base64 en cada petición, y Base64 se decodifica sin clave.
¿Qué hacen los flags `-c` y `-B` de `htpasswd`?;;`-c` crea el fichero (solo con el primer usuario, si no lo sobrescribe); `-B` guarda el hash con bcrypt.
¿Dónde va el fichero `.htpasswd` y con qué permisos?;;Fuera del contenido servido (p. ej. `/etc/apache2/`), `root:www-data` y `640`: solo Apache lo lee.
¿Qué responde Apache a una zona con autenticación básica si no se envían credenciales?;;`401 Unauthorized` con la cabecera `WWW-Authenticate: Basic realm="..."`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso|Control de acceso con Require]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache|HTTPS en Apache]]: requisito para usarla
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Logs-De-Apache|Logs de Apache]]: el usuario autenticado aparece en el access log
