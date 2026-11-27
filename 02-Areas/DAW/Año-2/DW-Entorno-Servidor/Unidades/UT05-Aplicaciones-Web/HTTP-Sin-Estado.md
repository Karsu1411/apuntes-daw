---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut05-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "HTTP no guarda memoria entre peticiones: cada una llega sola y el servidor no sabe quién la hace; cookies y sesiones construyen esa memoria"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 5 Aplicaciones web (RA4), presentación «Construyendo memoria en la web: gestión de estado HTTP en PHP»"
aliases: ["HTTP sin estado (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# HTTP sin estado

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/_MOC|UT05 — Aplicaciones web]]

## Concepto

HTTP es un protocolo **sin estado** (*stateless*): cada petición es independiente y el servidor no sabe que dos peticiones vienen del mismo usuario. "Hola, soy X", "añade esto a mi carrito" y "carga mi perfil" le llegan como tres desconocidos. La memoria (quién eres, qué llevas en el carrito) hay que construirla encima: con [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|cookies]] en el navegador o con [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|sesiones]] en el servidor.

## Sintaxis

No hay sintaxis propia: es una propiedad del protocolo. Se ve en las cabeceras de cada petición en DevTools → Network: sin cookie, nada en la petición identifica al usuario.

```text
GET /carrito.php HTTP/1.1
Host: localhost
(ninguna cabecera dice quién eres)
```

## Ejemplo mínimo

```php
<?php
// contador.php: sin estado, siempre imprime 1
$visitas = 0;
$visitas++;
echo $visitas;
```

Cómo verificarlo: recarga varias veces; siempre sale 1, porque cada petición ejecuta el script desde cero. Con [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|sesiones]] sí cuenta.

## Errores encontrados

- Pensar que una variable de PHP "sobrevive" entre peticiones: el script empieza de cero en cada una.

## Cuándo usarlo frente a alternativas

- No se elige: es el punto de partida. Lo que se elige es dónde guardar la memoria: en el cliente ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|cookies]]) o en el servidor ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|sesiones]]).

## Preguntas de repaso
¿Qué significa que HTTP no tiene estado?;;Que cada petición es independiente: el servidor no sabe que dos peticiones vienen del mismo usuario si no se usa una cookie o una sesión.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|Cookies]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Sesiones-PHP|Sesiones en PHP]]
