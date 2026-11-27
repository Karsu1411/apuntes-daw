---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "KeepAlive reutiliza una conexión para varias peticiones; MaxKeepAliveRequests limita cuántas y KeepAliveTimeout cuánto espera inactiva; aparecen en la cabecera Keep-Alive: timeout=5, max=100"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 3 «Conexiones y tiempos»"
aliases: ["KeepAlive (Apache)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, tema/redes, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Keep-alive y tiempos de conexión

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

HTTP/1.1 puede reutilizar una conexión TCP para varias peticiones (*keep-alive*) y ahorrarse abrir una nueva cada vez. Apache lo controla con cuatro directivas. El equilibrio: mantener conexiones ahorra tiempo, pero cada conexión inactiva ocupa recursos del servidor.

## Sintaxis

```apache
Timeout 300              # segundos de espera en una operación antes de dar la conexión por perdida
KeepAlive On             # reutilizar conexiones
MaxKeepAliveRequests 100 # peticiones máximas por conexión
KeepAliveTimeout 5       # segundos que espera una conexión inactiva a la siguiente petición
```

En Ubuntu están en `apache2.conf`.

## Ejemplo mínimo

```bash
curl -I --http1.1 -H "Connection: keep-alive" http://localhost
```

```text
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive
```

Cómo verificarlo: `timeout` es `KeepAliveTimeout` y `max` es `MaxKeepAliveRequests`; `grep -rn "KeepAlive" /etc/apache2/` muestra dónde se definen.

## Errores encontrados

- Subir `KeepAliveTimeout` en un servidor con mucho tráfico: se llena de conexiones que no hacen nada y no quedan hilos para las nuevas (con el MPM `event` duele menos, porque las inactivas las lleva un hilo aparte).
- Confundir `Timeout` (espera en una operación) con `KeepAliveTimeout` (espera entre peticiones en la misma conexión).

## Cuándo usarlo frente a alternativas

- **`KeepAliveTimeout` bajo (el 5 por defecto) frente a alto:** bajo en servidores con muchos clientes; más alto solo si los mismos clientes hacen muchas peticiones seguidas y sobra capacidad.

## Preguntas de repaso
¿Qué controla `KeepAliveTimeout`?;;Los segundos que Apache mantiene abierta una conexión inactiva esperando otra petición.
¿Qué dos directivas aparecen en la cabecera `Keep-Alive: timeout=5, max=100`?;;`timeout` = `KeepAliveTimeout`; `max` = `MaxKeepAliveRequests`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/MPM|MPM]]: cómo se reparten las conexiones entre procesos e hilos
