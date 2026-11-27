---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Esquema, credenciales (inseguras), dominio (DNS), puerto (80/443 por defecto), ruta, query string (queda en logs: nunca contraseñas) y fragmento # (nunca llega al servidor)"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Arquitecturas web» y guía de repaso propia del 2026-10-26"
aliases: ["Partes de una URL"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/redes, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Anatomía de una URL

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Una URL tiene hasta siete partes. La **query string** queda en el historial y en los logs: nunca contraseñas (van en el cuerpo de un POST). El **fragmento** (`#`) **nunca llega al servidor**: solo lo usa el navegador.

## Sintaxis

```text
https://usuario:clave@www.ejemplo.com:8443/productos/zapatillas?color=azul&talla=42#opiniones
└esquema└credenciales└dominio (DNS)   └puerto└ruta              └query string        └fragmento
```

| Parte | Nota |
|---|---|
| Esquema | `http` o `https` |
| Credenciales | En desuso e inseguras |
| Dominio | Se traduce a IP por DNS |
| Puerto | 80 en HTTP y 443 en HTTPS por defecto |
| Query string | Parámetros `clave=valor` separados por `&` |
| Fragmento | Posición dentro de la página; no se envía |

## Ejemplo mínimo

```bash
curl -v 'http://localhost/index.html?x=1#abajo' 2>&1 | grep '^> GET'
```
Cómo verificarlo: la línea enviada es `GET /index.html?x=1 HTTP/1.1`: el `#abajo` no viaja.

## Errores encontrados

- ⚠️ Pensar que el fragmento llega al servidor.
- Datos sensibles en la query string.

## Cuándo usarlo frente a alternativas

- Query string para filtros y búsquedas; fragmento para enlazar a una sección; nada secreto en la URL.

## Preguntas de repaso
¿Llega al servidor el fragmento `#` de una URL?;;No, solo lo usa el navegador.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Metodos-HTTP|Métodos HTTP]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Cabeceras-HTTP|Cabeceras HTTP]]
