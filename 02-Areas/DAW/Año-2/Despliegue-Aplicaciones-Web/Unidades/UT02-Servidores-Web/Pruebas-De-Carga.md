---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "ab (ApacheBench, paquete apache2-utils) lanza -n peticiones con -c a la vez y mide peticiones por segundo, tiempo por petición y fallos; se sube la concurrencia por pasos mirando el error log"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 9 «Pruebas de carga»"
aliases: ["ApacheBench ab (Apache)"]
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

# Pruebas de carga con ab

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Las pruebas de funcionamiento usan una petición; falta saber cómo se comporta el servidor con **muchas a la vez**. **ApacheBench** (`ab`), del paquete `apache2-utils` (el mismo que `htpasswd`), lanza muchas peticiones y mide el resultado. Una prueba útil **sube la concurrencia por pasos** y observa qué cambia.

## Sintaxis

```bash
sudo apt install apache2-utils
ab -n 1000 -c 20 http://localhost/     # -n peticiones totales, -c simultáneas
```

Líneas que importan del resultado: `Complete requests`, `Failed requests`, `Requests per second` y `Time per request`.

## Ejemplo mínimo

```bash
ab -n 2000 -c 10  http://localhost/
ab -n 2000 -c 50  http://localhost/
ab -n 2000 -c 200 http://localhost/
sudo tail /var/log/apache2/error.log   # ¿aviso de MaxRequestWorkers?
```

Cómo verificarlo: comparar `Failed requests` y `Time per request` entre las tres; mientras corre, mirar el error log y el consumo de recursos.

## Errores encontrados

- `ab http://localhost` sin barra final: `ab` exige ruta (`http://localhost/`).
- Confundir `-k` de `ab` (activa keep-alive) con `-k` de `curl` (no verifica el certificado).
- Sacar conclusiones de una sola ejecución: se sube la concurrencia por pasos.

## Cuándo usarlo frente a alternativas

- **`ab` frente a `curl -w` con tiempos:** `curl` mide una petición por fases; `ab`, el comportamiento con muchas simultáneas, que es donde aparece el límite de [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/MPM|`MaxRequestWorkers`]].

## Preguntas de repaso
¿Qué significan `-n` y `-c` en `ab`?;;`-n`: número total de peticiones; `-c`: cuántas se hacen a la vez.
¿Qué paquete trae `ab` y `htpasswd` en Ubuntu?;;`apache2-utils`.
¿Dónde se ve que un servidor saturado ha llegado a su límite en una prueba de carga?;;En el error log, con el aviso de `MaxRequestWorkers`, y en el aumento del tiempo por petición o de los fallos.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Funcionamiento|Pruebas de funcionamiento]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/MPM|MPM]]
