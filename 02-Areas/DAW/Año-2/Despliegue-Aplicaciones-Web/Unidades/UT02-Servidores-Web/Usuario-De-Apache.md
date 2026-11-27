---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "El proceso principal corre como root para abrir puertos bajos y los hijos como un usuario sin privilegios (www-data o daemon); si ese usuario no puede leer un fichero, Apache da 403"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 3 «Parámetros de administración»"
aliases: ["Usuario www-data (Apache)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, tema/linux, tema/seguridad, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Usuario de Apache y permisos

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Apache arranca un proceso principal como **root**, porque abrir un puerto por debajo del 1024 (80, 443) exige privilegios. El trabajo lo hacen procesos hijos con un **usuario sin privilegios** (`User` y `Group`): `www-data` en Ubuntu, `daemon` en la imagen `httpd`. Consecuencia: todo lo que se sirve tiene que poder leerlo ese usuario, o la respuesta es **403** aunque el fichero exista y la configuración esté bien.

## Sintaxis

```bash
ps aux | grep apache2                 # un root y varios www-data
grep -n "APACHE_RUN_USER\|APACHE_RUN_GROUP" /etc/apache2/envvars   # dónde se define en Ubuntu
ls -l /var/www/tienda/oferta.html     # permisos del fichero servido
sudo chmod 644 fichero                # rw- r-- r--: el resto (www-data) puede leer
sudo chmod 755 carpeta                # las carpetas necesitan x para entrar
```

## Ejemplo mínimo

```bash
echo "<h1>Oferta</h1>" | sudo tee /var/www/html/oferta.html
sudo chmod 600 /var/www/html/oferta.html          # solo root puede leer
curl -s -o /dev/null -w "%{http_code}\n" http://localhost/oferta.html   # 403
sudo tail -n 1 /var/log/apache2/error.log         # ... Permission denied ...
sudo chmod 644 /var/www/html/oferta.html
curl -s -o /dev/null -w "%{http_code}\n" http://localhost/oferta.html   # 200
```

Cómo verificarlo: el 403 va acompañado en el error log de un mensaje de permisos (`Permission denied`, con su código `AH`); con `644` pasa a 200.

## Errores encontrados

- Desplegar ficheros copiados "tal cual" desde otro equipo, con permisos `600`: 403. Se revisa con `ls -la`.
- Dar `777` para "arreglar" un 403: funciona, pero deja escribir a cualquiera. Basta lectura para el resto (`644` en ficheros, `755` en carpetas).
- Confundir este 403 con uno de `Require`: el error log distingue `Permission denied` (permisos del sistema) de `client denied by server configuration` (regla de acceso).

## Cuándo usarlo frente a alternativas

- **Permisos para "otros" frente a cambiar el grupo:** `644` cuando el contenido es público; `chown root:www-data` + `640` cuando solo Apache debe leerlo (como el fichero de contraseñas de [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Autenticacion-Basica|autenticación básica]]).

## Preguntas de repaso
¿Por qué Apache tiene un proceso como root y el resto como `www-data`?;;Root solo para abrir puertos por debajo del 1024; el trabajo lo hacen hijos sin privilegios, más seguro si se comprometen.
¿Por qué un fichero que existe puede dar 403 en Apache?;;Porque el usuario de Apache (`www-data` o `daemon`) no puede leerlo, o una regla `Require` lo deniega.
Permisos numéricos mínimos para que Apache sirva un fichero y entre en su carpeta;;Fichero `644` (lectura para todos); carpeta `755` (lectura y entrada para todos).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Logs-De-Apache|Logs de Apache]]: dónde se ve el motivo del 403
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso|Control de acceso]]: el otro origen de un 403
