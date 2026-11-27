---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "El cerebro agrupa lo que ve: proximidad, semejanza, cierre, región común, figura-fondo y continuidad; el diseño lo aprovecha para que se entienda qué va con qué sin leer"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.1; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Gestalt (DIW)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/diseno-web, flashcards/diw]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-visual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Principios de la Gestalt

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

El cerebro no ve elementos sueltos: busca **grupos y formas** automáticamente. Los principios de la **Gestalt** describen cómo, y el diseño los aprovecha para que se entienda qué va con qué sin leer.

*[imagen no publicada]*

## Sintaxis

| Principio | Qué dice | En una web |
|---|---|---|
| Proximidad | Lo cercano se ve como grupo | Foto, título y precio juntos en una tarjeta |
| Semejanza | Lo parecido es de la misma familia | Todos los enlaces del mismo color |
| Cierre | El cerebro completa figuras | Iconos de trazos que no se tocan |
| Región común | Lo que comparte fondo o borde es un grupo | Tarjeta con fondo de color |
| Figura-fondo | Un objeto destaca sobre un fondo | Modal sobre fondo oscurecido |
| Continuidad | Seguimos líneas y direcciones | Fila de tarjetas que invita a seguir |

## Ejemplo mínimo

```css
.tarjeta { background: #FFF; padding: 16px; border-radius: 12px; }   /* región común */
.tarjeta h3 { margin-bottom: 4px; }                                /* proximidad: título pegado al precio */
.tarjetas { display: grid; gap: 32px; }                            /* más espacio entre grupos que dentro */
```
Cómo verificarlo: entorna los ojos ante la página: los grupos tienen que seguir viéndose.

## Errores encontrados

- Separar igual lo que va junto y lo que no: todo parece un mismo grupo.
- *(fuera del temario)* Cuando compiten, la región común pesa más que la proximidad: cuatro elementos a la misma distancia se ven como dos parejas si dos comparten fondo.

## Cuándo usarlo frente a alternativas

- Proximidad y región común para agrupar; semejanza para decir "esto es lo mismo" (todos los botones iguales).

## Preguntas de repaso
Foto, título y precio juntos se ven como un grupo: ¿qué principio de la Gestalt es?;;Proximidad.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Jerarquia-Visual|Jerarquía visual]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Principios-CRAP|Principios CRAP]]
- Fuente: temario de la UT1, «Los principios de la Gestalt»; diapositivas, 5
