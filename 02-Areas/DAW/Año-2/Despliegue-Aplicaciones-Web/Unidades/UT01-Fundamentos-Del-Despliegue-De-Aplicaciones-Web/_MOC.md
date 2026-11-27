---
tipo: moc
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-10-27
resumen: "RA1 y RA6: índice de la UT1, qué es desplegar, HTTP y arquitecturas web, control de versiones con Git y contenedores con Docker, con una nota por concepto"
autoria: ia
revisado_ia: 
tags: []
cssclasses: [karsu, karsu-tipo-moc]
---

> [!info]- Guía: MOC
> Índice de un proyecto, área o subárea. Siempre **_MOC.md** en la raíz de su carpeta.
> Lista a mano los enlaces principales: son los que cuentan para el grafo.
> Las consultas de abajo se rellenan solas.
> **resumen:** qué es este ámbito, en una línea.
> Un MOC principal (raíz de un proyecto o área) sale sin línea Parte de.

# UT01 — Fundamentos del despliegue de aplicaciones web

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/_MOC|Unidades — Despliegue]]


## Descripción

**Desplegar** es poner una aplicación a funcionar en un servidor para que se pueda usar desde internet; el problema de fondo es "en mi ordenador funciona". La UT1 da las bases: HTTP y arquitecturas web, Git para el código y su historial, y Docker para empaquetar la aplicación con todo lo que necesita.

| RA | Peso en el módulo | Esta UT cuenta | CE |
|---|---|---|---|
| RA1 · Implanta arquitecturas web | 15 % | 40 % del RA (cuaderno 5 % + prueba 35 %) | a (arquitecturas: características, ventajas e inconvenientes), b (fundamentos y protocolos del servidor web), e (virtualización en la nube y en contenedores), g (estructura y recursos de una aplicación web), h (requerimientos de la implantación) |
| RA6 · Documentación, control de versiones e integración continua | 25 % | 25 % del RA (cuaderno 5 % + prueba 20 %) | e (instalar, configurar y usar un sistema de control de versiones), f (accesibilidad y seguridad de la información y el código en el sistema de control de versiones) |

Cada concepto tiene su nota, pensada como documentación para consultar al desplegar: qué es, sintaxis, ejemplo con cómo verificarlo, errores (las "trampas de examen" de la guía, con ⚠️), cuándo usarlo y 1–2 tarjetas (`flashcards/despliegue`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27): 20 notas de concepto. En el plan de estudio, la parte práctica (Git y Docker) va transversal: Git desde el primer día y Docker dentro del tramo 2, con DWES.

## Enlaces clave


**Desplegar**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Que-Es-Desplegar|Qué es desplegar]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Partes-De-Una-Aplicacion-Web|Partes de una aplicación web]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Arquitecturas-Web|Arquitecturas web]]

**HTTP**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Metodos-HTTP|Métodos HTTP]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Anatomia-De-Una-URL|Anatomía de una URL]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Cabeceras-HTTP|Cabeceras HTTP]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Codigos-De-Estado|Códigos de estado HTTP]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/HTTPS-Y-Versiones|HTTPS y versiones de HTTP]]

**Git (RA6)**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Git-Zonas-Y-Comandos|Git: zonas y comandos básicos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Ramas-Y-Merge|Ramas, merge y conflictos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Gitignore|.gitignore]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Repositorios-Remotos|Repositorios remotos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Seguridad-En-Git|Seguridad en Git]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Software-Libre|Software libre]]

**Docker**
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Contenedores-Frente-A-Maquinas-Virtuales|Contenedores frente a máquinas virtuales]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Imagenes-Y-Contenedores|Imágenes y contenedores]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Volumenes-Y-Redes|Volúmenes y redes en Docker]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Comandos-Docker|Comandos de Docker]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Dockerfile|Dockerfile]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Docker-Compose|Docker Compose]]

## Objetivo práctico de la unidad

Tener una aplicación web funcionando en contenedores con su código bajo control de versiones: imagen propia construida con un `Dockerfile`, base de datos con datos persistentes en un volumen, todo levantado con Docker Compose, y el proyecto en Git sin secretos subidos.

### Requisitos y versiones

- Docker instalado en el portátil (es el que usa el entorno de DWES). Si no arranca: `systemctl status docker`.
- Puertos ocupados: el entorno de DWES usa el 80 y el 3306. Para los ejercicios, otros puertos (3000, 5432, 8080) o pararlo antes con `docker compose down` en `~/dev/daw/entorno-servidor`.
- Git con usuario `Karsu1411`; el vault es un repositorio, así que los ejercicios de Git van en carpetas aparte: `~/dev/daw/despliegue/ejercicios/ut01/`.

### Pasos

1. Inicializar el repositorio (`git init`) con un `.gitignore` que excluya `.env` y `node_modules` desde el primer commit.
2. Escribir el `Dockerfile` con una imagen base de versión fijada y las dependencias copiadas antes que el código.
3. Añadir un `.dockerignore`.
4. Construir la imagen: `docker build -t app:1.0 .`
5. Escribir `docker-compose.yml` con la app y la base de datos (volumen con nombre, contraseña en `.env`) y un `.env.example`.
6. Levantar con `docker compose up -d` y revisar con `docker compose logs -f`.
7. Hacer commit de todo salvo `.env` y subirlo con `git push`.

### Configuración

Ejemplo del aula: la aplicación Node de [ipererol/0614-UT01-Basic-Containers-Example-App](https://github.com/ipererol/0614-UT01-Basic-Containers-Example-App), clonada en `~/dev/daw/despliegue/0614-UT01-Basic-Containers-Example-App` (Express en el puerto 3000, rutas `/` y `/salud`). El `Dockerfile` que hay ahí, sin commit, es el que se escribió en clase el 05-10:

```dockerfile
FROM node
WORKDIR /var/app/
ADD . .
RUN npm install
CMD ["node","index.js"]
```

Funciona, pero tiene los fallos de "Errores corregidos": se mejora en el ejercicio 2.

### Cómo verificar

- `docker ps`: los contenedores están `Up`.
- `curl http://localhost:3000/salud` responde `{"estado":"ok"}`.
- `docker compose down` y `up -d` de nuevo: los datos de la base de datos siguen.
- `git status --ignored`: `.env` aparece como ignorado y no sale en `git log -- .env`.

### Diagrama

```text
Navegador ──HTTP :3000──▶ [contenedor app] ──red de Compose, "db:5432"──▶ [contenedor db] ──▶ volumen datos_postgres
                         (imagen app:1.0,                                  (postgres:16)
                          Dockerfile)
Código ──git add/commit──▶ repositorio local ──git push──▶ GitHub (sin .env)
```

## Ejercicios

En `~/dev/daw/despliegue/ejercicios/ut01/`. Cada ejercicio mezcla varios conceptos. Al menos 10 minutos de intento antes de abrir la solución. Lo que descarga imágenes de Docker Hub necesita conexión.

**1. Volumen que sobrevive (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Comandos-Docker|comandos]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Volumenes-Y-Redes|volúmenes]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Imagenes-Y-Contenedores|imagen y contenedor]].* Arranca un PostgreSQL 16 llamado `db` con contraseña `ejercicio`, el puerto 5433 de tu equipo y un volumen con nombre `datos_ej1`. Crea una tabla con una fila, borra el contenedor (no el volumen), crea otro igual con el mismo volumen y comprueba que la fila sigue ahí. Al final limpia todo.

> [!success]- Solución
> ```bash
> docker run -d --name db -e POSTGRES_PASSWORD=ejercicio -p 5433:5432 \
>   -v datos_ej1:/var/lib/postgresql/data postgres:16
> sleep 5
> docker exec -it db psql -U postgres -c "CREATE TABLE prueba (n int); INSERT INTO prueba VALUES (42);"
> docker rm -f db                      # borra el contenedor; el volumen queda
> docker volume ls                     # datos_ej1 sigue ahí
> docker run -d --name db -e POSTGRES_PASSWORD=ejercicio -p 5433:5432 \
>   -v datos_ej1:/var/lib/postgresql/data postgres:16
> sleep 5
> docker exec -it db psql -U postgres -c "SELECT * FROM prueba;"   # sale 42
> docker rm -f db && docker volume rm datos_ej1                   # limpieza
> ```
> Si el segundo `docker run` se hace sin `-v`, la tabla no existe: el contenedor nuevo empieza vacío.

**2. Dockerfile bien hecho (medio).** *Mezcla: [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Dockerfile|Dockerfile]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Partes-De-Una-Aplicacion-Web|partes de la app]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Comandos-Docker|comandos]].* Copia la aplicación del aula a `ut01/app` (sin `.git` ni `Dockerfile`) y escribe un `Dockerfile` y un `.dockerignore` que corrijan los fallos de "Errores corregidos". Constrúyela como `app:1.0`, arráncala en el puerto 3000 y comprueba `/salud`. Después cambia el texto de la ruta `/`, vuelve a construir y fíjate en qué pasos dicen `CACHED`.

> [!success]- Solución
> ```bash
> mkdir -p ~/dev/daw/despliegue/ejercicios/ut01/app && cd ~/dev/daw/despliegue/ejercicios/ut01/app
> cp ~/dev/daw/despliegue/0614-UT01-Basic-Containers-Example-App/{index.js,package.json} .
> ```
> ```dockerfile
> # Dockerfile
> FROM node:22-alpine
> WORKDIR /app
> COPY package*.json ./
> RUN npm install --omit=dev
> COPY . .
> EXPOSE 3000
> CMD ["node", "index.js"]
> ```
> ```text
> # .dockerignore
> node_modules
> .git
> .env
> *.log
> ```
> ```bash
> docker build -t app:1.0 .
> docker run -d -p 3000:3000 --name app app:1.0
> curl http://localhost:3000/salud          # {"estado":"ok"}
> # cambiar el texto de "/" en index.js y reconstruir:
> docker build -t app:1.1 .                 # FROM, WORKDIR, COPY package*.json y RUN npm install salen CACHED
> docker rm -f app
> ```

**3. Compose con app y base de datos (medio-alto, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Docker-Compose|Compose]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Dockerfile|Dockerfile]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Volumenes-Y-Redes|volúmenes y redes]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Gitignore|.gitignore]].* En `ut01/compose/`, un `docker-compose.yml` con dos servicios: `app` (construida con el Dockerfile del ejercicio 2, puerto 3000) y `db` (`postgres:16`, volumen `datos_postgres`), con la contraseña en un `.env` y una variable `DATABASE_URL` en la app que apunte a la base de datos por nombre. Añade un `.env.example`. Levántalo, mira los logs, páralo con `down` y vuelve a levantarlo; explica qué pasa con los datos con `down` y con `down -v`.

> [!success]- Solución
> ```yaml
> # docker-compose.yml
> services:
>   app:
>     build: ../app
>     ports:
>       - "3000:3000"
>     environment:
>       - DATABASE_URL=postgres://postgres:${DB_PASSWORD}@db:5432/postgres
>     depends_on:
>       - db
>   db:
>     image: postgres:16
>     environment:
>       - POSTGRES_PASSWORD=${DB_PASSWORD}
>     volumes:
>       - datos_postgres:/var/lib/postgresql/data
> volumes:
>   datos_postgres:
> ```
> ```text
> # .env (no se sube)          # .env.example (sí se sube)
> DB_PASSWORD=ejercicio         DB_PASSWORD=
> ```
> ```bash
> docker compose up -d
> docker compose logs -f        # Ctrl+C para salir
> docker compose down           # contenedores y red fuera; el volumen datos_postgres sigue
> docker compose up -d          # la base de datos conserva lo que tenía
> docker compose down -v        # ahora también se borra el volumen: los datos se pierden
> ```
> La URL usa `@db` porque Compose crea una red y los servicios se encuentran por su nombre. `depends_on` solo hace que `db` arranque antes, no que esté lista.

**4. Git: ramas, conflicto y un secreto subido (medio).** *Mezcla: [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Git-Zonas-Y-Comandos|zonas]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Ramas-Y-Merge|ramas y conflictos]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Gitignore|.gitignore]], [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Seguridad-En-Git|seguridad]].* En `ut01/git/`: crea un repositorio con un `README.md` ("Título: Mi web") y haz el primer commit. Crea la rama `rama-titulo`, cambia el título a "Tienda" y haz commit; vuelve a `main`, cámbialo a "Blog" y haz commit; fusiona `rama-titulo` en `main` y resuelve el conflicto dejando "Título: Tienda y blog". Después crea un `.env` con `DB_PASSWORD=secreta`, haz commit por error, añade `.env` al `.gitignore` y deja de seguirlo. Comprueba que la contraseña sigue en el historial y di qué habría que hacer si el repositorio fuera público.

> [!success]- Solución
> ```bash
> git init -b main
> echo "Título: Mi web" > README.md && git add README.md && git commit -m "Añade el README"
> git switch -c rama-titulo
> echo "Título: Tienda" > README.md && git commit -am "Cambia el título a Tienda"
> git switch main
> echo "Título: Blog" > README.md && git commit -am "Cambia el título a Blog"
> git merge rama-titulo         # CONFLICTO (contenido): Conflicto de fusión en README.md
> # README.md tiene las marcas <<<<<<< HEAD / ======= / >>>>>>> rama-titulo
> echo "Título: Tienda y blog" > README.md
> git add README.md && git commit -m "Fusiona rama-titulo resolviendo el título"
> git branch -d rama-titulo
>
> echo "DB_PASSWORD=secreta" > .env && git add .env && git commit -m "Añade configuración"
> echo ".env" > .gitignore && git add .gitignore && git commit -m "Ignora .env"
> git status                    # .env sigue saliendo como modificado si cambia: el .gitignore no basta
> git rm --cached .env && git commit -m "Deja de seguir .env"
> git status --ignored          # ahora .env aparece como ignorado
> git log --oneline -- .env     # sigue en dos commits
> git show HEAD~2:.env          # DB_PASSWORD=secreta
> ```
> Si el repositorio fuera público, lo primero es **rotar** la contraseña (anularla y crear otra): el commit antiguo la sigue mostrando aunque el fichero ya no se siga.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual, desde una carpeta vacía.
2. **+3 días:** con un `healthcheck` en la base de datos y `depends_on` con `condition: service_healthy`, y un `.env.example` subido a Git sin el `.env`.
3. **+7 días:** la aplicación de DWES (PHP + Apache + MariaDB) en lugar de la de Node, con su propio Dockerfile basado en `php:8.0-apache` (junta UT01 y UT02).
4. **+21 días:** el proyecto en GitHub con rama protegida, una rama por cambio y un Pull Request revisado (aunque lo revises tú).
5. **Cada 21 días después:** despliega un proyecto de portfolio con Compose y documenta en su README cómo levantarlo desde cero.

## Ojo: material vs. versión actual

| Tema | Lo que dice el material (puede salir así en el examen) | Lo que se recomienda hoy |
|---|---|---|
| Instalar dependencias en la imagen | `RUN npm install --production` | `--production` sigue funcionando pero npm lo marca como obsoleto; el equivalente actual es `npm install --omit=dev` (o `npm ci --omit=dev` si hay lockfile) |
| Etiqueta de la imagen base | `FROM node:alpine` | Sin número de versión es casi como `latest`: se fija también la versión (`node:22-alpine`) |
| Compose | Fichero `docker-compose.yml` | Compose v2 lee también `compose.yaml` y la clave `version:` ya no hace falta |

## Dudas / por aclarar


## Cómo lo aplico

En cada proyecto con base de datos: `docker-compose.yml` con versiones fijadas, volumen con nombre para los datos, contraseñas en un `.env` que está en el `.gitignore` y un `.env.example` que sí se sube. Es exactamente lo que ya uso a diario en el entorno de DWES: allí están los volúmenes (`datos`), los puertos (`80:80`, `3306:3306`), la red por nombre (`DB_HOST: db`) y `docker compose up -d` / `down`. En Git, commits pequeños con mensajes que digan qué cambia, una rama por cambio y `pull` antes de `push`.

## Material de clase

- Examen 1 (2026-10-26)
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 de DWES]]: el mismo HTTP visto desde PHP
- Adjuntos: arquitecturas web, control de versiones, contenedores y guía de repaso

### Apuntes originales de clase

```text
estamos viendo como se usa docker.
creación de imágenes propias 
examen 26 Octubre.
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]
- Docker para DWES: el mismo Compose que se usa a diario
