---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-11-21
resumen: "XAMPP integra Apache, MySQL/MariaDB, PHP y Perl; en clase la 8.0.30 en /opt/lampp con su panel y phpMyAdmin; en el portátil, Docker con las mismas versiones"
fuente: "Aula virtual de DWES (David Arroyo), U.T.1 Arquitecturas y tecnologías de servidor (RA1): presentaciones «El protocolo de las páginas web (HTTP)» y «Anatomía de la red», infografía de tres capas, guía de XAMPP y revisión de la prueba escrita de RA1"
aliases: ["XAMPP (DWES)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/redes, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Entorno de desarrollo: XAMPP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]]

## Concepto

**XAMPP** es un paquete que integra **Apache** (servidor web), **MySQL/MariaDB** (base de datos), **PHP** y **Perl** para tener el servidor en el propio equipo. En clase, la versión 8.0.30 en Linux, en `/opt/lampp`, con un panel para arrancar Apache y MySQL y phpMyAdmin en `http://localhost`. En el portátil se usa Docker con las mismas versiones.

## Sintaxis

```bash
chmod +x xampp-linux-x64-8.0.30-0-installer.run
sudo ./xampp-linux-x64-8.0.30-0-installer.run
cd /opt/lampp && sudo ./manager-linux-x64.run   # panel
/opt/lampp/bin/mysql -u usuario -p              # consola de la BD
```
```sql
CREATE USER 'mensajeria'@'localhost' IDENTIFIED BY '...';
GRANT ALL PRIVILEGES ON mensajeria.* TO 'mensajeria'@'localhost';
```

## Ejemplo mínimo

En el portátil: `docker compose up -d` en `~/dev/daw/entorno-servidor` y abrir `http://localhost` y `http://localhost:8081` (phpMyAdmin).

Cómo verificarlo: `curl -sI http://localhost/ | grep Server` muestra Apache.

## Errores encontrados

- **`chmod 777`** (como dice la guía): da escritura a todo el mundo; para ejecutar el instalador basta `chmod +x`.
- `GRANT ... IDENTIFIED BY` (la guía): MariaDB lo acepta, MySQL 8 lo eliminó. Lo seguro: `CREATE USER` y luego `GRANT` sin `IDENTIFIED BY`.
- En Docker, los usuarios con `@'%'`, no `@localhost` ("Access denied").

## Cuándo usarlo frente a alternativas

- XAMPP en el aula; Docker en el portátil (mismas versiones, nada instalado en el sistema).

## Preguntas de repaso
¿Qué componentes integra XAMPP?;;Apache (servidor web), MySQL/MariaDB (base de datos), PHP y Perl.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Arquitectura-De-Tres-Capas|Arquitectura de tres capas]]
