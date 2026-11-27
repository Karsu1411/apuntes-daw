---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Require decide quién entra (all granted, all denied, ip, user, valid-user, group) dentro de Directory, Location o Files; Ubuntu deniega todo el disco y permite solo /var/www, y negar da 403"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 6 «Autenticación y control de acceso»"
aliases: ["Require (Apache)"]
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

# Control de acceso con Require

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Controlar el acceso son dos preguntas: **autenticación** (¿quién eres?, si no lo sabe: **401**) y **autorización** (¿puedes entrar?, si no: **403**). La autorización la decide **`Require`**, escrita dentro de un bloque que dice a qué recurso se aplica. Principio de Ubuntu: **denegar por defecto** todo el disco y permitir solo lo necesario.

## Sintaxis

| Bloque | Se aplica a |
|---|---|
| `<Directory /ruta>` | Una carpeta del disco y lo que contiene |
| `<Location "/url">` | Una ruta de la URL, esté o no en disco (imprescindible para contenido generado) |
| `<Files>` · `<FilesMatch>` | Ficheros por nombre |
| `.htaccess` | Una carpeta, si `AllowOverride` lo permite |

Orden de aplicación (gana el último si se contradicen): `<Directory>` y `.htaccess` → `<Files>` → `<Location>`.

| `Require` | Deja pasar a |
|---|---|
| `all granted` / `all denied` | Todos / nadie |
| `ip 127.0.0.1 ::1` · `ip 192.168.1.0/24` | Esas IP o ese rango |
| `user ana luis` | Esos usuarios autenticados |
| `valid-user` | Cualquier usuario autenticado del fichero |
| `group admins` | Miembros del grupo (`authz_groupfile`) |

Varias `Require` en un bloque: basta con que se cumpla una. `<RequireAny>` (al menos una) y `<RequireAll>` (todas) lo hacen explícito.

```apache
# Ubuntu, apache2.conf
<Directory />
    Require all denied
</Directory>
<Directory /var/www/>
    Require all granted
</Directory>
```

## Ejemplo mínimo

```apache
# /etc/apache2/conf-available/acceso.conf
<Directory /var/www/html/admin>
    Require ip 127.0.0.1 ::1
</Directory>
<Location "/.git">
    Require all denied
</Location>
```

```bash
sudo a2enconf acceso && sudo apache2ctl configtest && sudo systemctl reload apache2
curl -s -o /dev/null -w "%{http_code}\n" http://localhost/admin/                              # 200
curl -s -o /dev/null -w "%{http_code}\n" http://$(hostname -I | cut -d' ' -f1)/admin/          # 403: otra IP
curl -s -o /dev/null -w "%{http_code}\n" http://localhost/.git/config                        # 403
sudo tail -n 1 /var/log/apache2/error.log   # [authz_core:error] AH01630: client denied by server configuration
```

Cómo verificarlo: probar también desde una IP que no debe entrar; el error log anota cada denegación con `AH01630`.

## Errores encontrados

- `DocumentRoot` fuera de `/var/www/` da 403 hasta que se autoriza su `<Directory>`: es la regla de denegar por defecto.
- Comprobar solo que el administrador entra y no que los demás no: la mitad de la prueba ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Funcionamiento|lo prohibido sigue prohibido]]).
- Proteger con `<Directory>` una URL que no es una carpeta (la genera una aplicación): hace falta `<Location>`.
- Esperar que dos `Require` sueltas se exijan las dos: basta una; para exigir ambas, `<RequireAll>`.

## Cuándo usarlo frente a alternativas

- **Por IP frente a por usuario:** por IP para paneles internos que solo se usan desde la oficina o el propio servidor; por usuario ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Autenticacion-Basica|autenticación básica]]) cuando hay que entrar desde cualquier sitio.

## Preguntas de repaso
Diferencia entre autenticación y autorización;;Autenticación: ¿quién eres? (si falta, 401). Autorización: ¿puedes entrar? (si no, 403).
¿Cuándo hace falta `<Location>` en lugar de `<Directory>`?;;Cuando la URL no corresponde a una carpeta del disco, como el contenido que genera una aplicación.
Con dos `Require` en el mismo bloque, ¿se exigen las dos?;;No: basta una. Para exigir todas, `<RequireAll>`.
¿Qué regla de acceso trae Ubuntu por defecto y por qué es buena?;;Deniega todo el disco (`<Directory />`) y permite solo `/var/www/`: denegar por defecto y permitir solo lo necesario.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Autenticacion-Basica|Autenticación básica]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Usuario-De-Apache|Usuario de Apache y permisos]]: el otro 403
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Directivas-Y-Contextos|Directivas y contextos]]
