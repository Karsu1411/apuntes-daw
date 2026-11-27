---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Con Options Indexes, una carpeta sin fichero índice muestra su contenido (Index of /...); en producción se desactiva con -Indexes y la carpeta da 403"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 3 y 7"
aliases: ["Options Indexes (Apache)"]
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

# Listado de carpetas (Options Indexes)

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

`Options` activa o desactiva comportamientos en una carpeta. Con **`Indexes`**, si se pide una carpeta sin fichero índice, Apache genera un listado de su contenido (`Index of /carpeta`). Puede publicar copias de seguridad o configuraciones que nadie quería enseñar, así que en producción se desactiva con **`-Indexes`**.

## Sintaxis

```apache
<Directory /var/www/>
    Options Indexes FollowSymLinks   # Ubuntu por defecto: lista carpetas y sigue enlaces
</Directory>

<Directory /var/www/tienda>
    Options -Indexes                 # quita solo Indexes, conserva lo demás
</Directory>
```

`FollowSymLinks` permite seguir enlaces simbólicos dentro de la carpeta.

## Ejemplo mínimo

```bash
sudo mkdir /var/www/html/prueba
echo "hola" | sudo tee /var/www/html/prueba/fichero.txt
curl -s http://localhost/prueba/ | grep -o "Index of /prueba"   # listado visible
# añadir el bloque con Options -Indexes, configtest y reload
curl -s -o /dev/null -w "%{http_code}\n" http://localhost/prueba/              # 403
curl -s -o /dev/null -w "%{http_code}\n" http://localhost/prueba/fichero.txt   # 200: los ficheros siguen accesibles
```

Cómo verificarlo: la carpeta da 403 y los ficheros que contiene, 200 (`-Indexes` solo quita el listado, no protege los ficheros).

## Errores encontrados

- Creer que `-Indexes` oculta los ficheros: solo impide listar; quien conozca el nombre lo descarga.
- Escribir `Options Indexes` sin signo en un bloque más concreto: sustituye todas las opciones heredadas (se pierde `FollowSymLinks`); con `+`/`-` se modifican solo esas.

## Cuándo usarlo frente a alternativas

- **`-Indexes` frente a crear un `index.html` vacío:** `-Indexes` protege todas las carpetas a la vez y no depende de acordarse de crear ficheros.
- **`-Indexes` frente a `Require all denied`:** `-Indexes` deja descargar ficheros sueltos; para que no se vea nada de una ruta (como `/.git`), `Require all denied` ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Control-De-Acceso|Control de acceso]]).

## Preguntas de repaso
¿Qué hace `Options Indexes` y qué se pone en producción?;;Lista el contenido de una carpeta sin fichero índice; en producción `Options -Indexes`.
Con `Options -Indexes`, ¿qué devuelven la carpeta y un fichero suyo?;;La carpeta, 403; el fichero, 200 (solo se quita el listado).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Directivas-Basicas|Directivas básicas]]: `DirectoryIndex`
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Cabeceras-De-Seguridad|Cabeceras de seguridad]]: el resto del endurecimiento
