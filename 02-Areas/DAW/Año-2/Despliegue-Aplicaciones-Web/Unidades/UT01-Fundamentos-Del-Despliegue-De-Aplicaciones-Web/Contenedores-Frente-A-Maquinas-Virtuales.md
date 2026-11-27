---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Un contenedor comparte el kernel del anfitrión: arranca en segundos y gasta menos, pero aísla menos y solo ejecuta el mismo tipo de kernel; en Windows y macOS Docker Desktop crea una VM Linux por debajo"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del uso de contenedores», guía de repaso propia del 2026-10-26 y clase del 2026-10-05"
aliases: ["Contenedor vs VM"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/docker, tema/virtualizacion, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Contenedores frente a máquinas virtuales

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Un **contenedor** empaqueta la aplicación con todo lo que necesita y **comparte el kernel** del anfitrión; una **máquina virtual** lleva un sistema operativo completo propio. Por eso el contenedor es más ligero pero aísla menos. En Windows y macOS, Docker Desktop crea una pequeña VM Linux por debajo: Docker necesita kernel Linux.

## Sintaxis

| | Máquina virtual | Contenedor |
|---|---|---|
| Sistema operativo | Uno completo propio | Comparte el kernel del anfitrión |
| Arranque | Minutos | Segundos |
| Recursos | Más | Menos |
| Aislamiento | Más completo | Menos completo |
| Límite | Puede tener otro sistema | Solo el mismo tipo de kernel |

## Ejemplo mínimo

```bash
uname -r
docker run --rm alpine uname -r
```
Cómo verificarlo: los dos comandos dan la misma versión del kernel: el contenedor usa el del anfitrión.

## Errores encontrados

- Decir que un contenedor "tiene su propio sistema operativo": tiene sus librerías y programas, pero no su kernel.

## Cuándo usarlo frente a alternativas

- Contenedores para empaquetar aplicaciones; VM cuando hace falta otro sistema o más aislamiento.

## Preguntas de repaso
Diferencia entre contenedor y máquina virtual;;El contenedor comparte el kernel del anfitrión: arranca en segundos y gasta menos, pero aísla menos. La VM tiene su propio sistema operativo completo.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Imagenes-Y-Contenedores|Imágenes y contenedores]]
