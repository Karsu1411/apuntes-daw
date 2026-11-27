---
tipo: apunte
ambito: daw/año-2/digitalizacion-sect-productivos/unidades
estado: activo
fecha: 2026-10-27
resumen: "Cómo se plantea un plan de transformación digital: objetivos con OKRs, integración con sistemas legacy, ciberseguridad por áreas, idoneidad de los recursos humanos y hoja de ruta por fases"
fuente: "Aula virtual de Digitalización (Sara Martín), UT6 Proyecto de transformación (RA6): manual pedagógico \"Digitalización aplicada a los sectores productivos\" (bloques 1 a 4)"
autoria: ia
revisado_ia: 
tags: [formato/clase, tema/transformacion-digital, tema/seguridad, flashcards/digitalizacion, flujo/revisar]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-clase, karsu-naturaleza-conceptual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# UT06 — Proyecto de transformación

**Parte de:** [[02-Areas/DAW/Año-2/Digitalizacion-Sect-Productivos/Unidades/_MOC|Unidades]]

> [!note] Ampliado
> "Ideas clave" y "Notas" desarrollan los apuntes de clase; no son texto
> literal. Lo que se tomó en clase, tal cual, está en "Apuntes originales
> de clase".

> [!info] Solo el contenido de la unidad
> Esta nota recoge la teoría de la UT6. El proyecto que se entrega el
> 11-01-2027 no se trabaja aquí; su rúbrica y el ejemplo del aula están
> como adjuntos de referencia en "Relacionado".

## Ideas clave
- La transformación digital es un **medio para objetivos de negocio**, no un fin: primero qué se quiere conseguir y cómo se mide (**OKRs**), luego la tecnología.
- Ninguna empresa parte de cero: hay que hacer convivir lo nuevo con lo **legacy** mediante middleware, API gateways, colas de eventos y la nube.
- Cada área digitalizada amplía la superficie de ataque: **seguridad desde el diseño** y una auditoría área por área.
- La tecnología la operan personas: el plan incluye una **matriz de idoneidad de RRHH** con *upskilling*, *reskilling* y gestión del cambio.
- Todo termina en una **hoja de ruta por fases**, con entregables, responsables, presupuesto y comunicación interna.

## Notas

### RA6 y evaluación

**RA6:** desarrolla un proyecto de transformación digital de una empresa de un sector relacionado con el título, teniendo en cuenta los cambios que se deben producir según los objetivos de la empresa y la idoneidad de los RRHH. Pesa un **25 %** de la nota final, en la tercera evaluación. Cinco bloques: alineación estratégica, integración tecnológica, seguridad y RRHH, documentación y hoja de ruta, y el proyecto integrador.

### Bloque 1 · Alineación estratégica (CE a, b, c, e)

- Definir **OKRs** cuantificables, alinear áreas (producción, ventas, soporte, comunicación) en una visión común y priorizar procesos por impacto y esfuerzo.
- **OKR** = **Objetivo** (cualitativo, ambicioso, marca la dirección) + **Key Results** (numéricos, con plazo y verificables). Evitan invertir en tecnología sin saber qué se quiere ni cómo medirlo.
- Ejemplo de OKR: objetivo "automatizar la resolución de incidencias de nivel 1"; KR "un bot resuelve el 45 % de las peticiones sin intervención humana en 3 meses" y "tiempo de primera respuesta de 8 h a menos de 15 min".
- **Caso: consultora que pasa a SaaS.** Objetivo (a): ingresos recurrentes y predecibles (MRR). Alineación de áreas (b): ventas y soporte sobre el mismo CRM. Áreas digitalizables (c): despliegue con CI/CD y cobro recurrente automatizado. Necesidades futuras (e): microservicios en la nube para evitar deuda técnica.

### Bloque 2 · Integración tecnológica (CE d, f, i)

| Pieza | Qué hace |
|---|---|
| Middleware de integración | Capa intermedia que traduce y enruta mensajes entre sistemas distintos, sin modificarlos |
| API gateway | Punto de entrada único a los microservicios: autenticación, *rate limiting*, logs, enrutamiento (Kong, AWS API Gateway, NGINX) |
| Colas de eventos | Mensajería asíncrona (RabbitMQ, Kafka) que desacopla productores y consumidores; si el legacy va lento, los mensajes esperan sin perderse |
| Arquitectura cloud | Servicios gestionados (AWS, Azure, GCP) que escalan bajo demanda y se pagan por uso |

- **Ejemplo de middleware:** un endpoint `POST /api/v1/factura` recibe JSON y, además, escribe una línea `id;cliente;importe` en un fichero plano que el sistema contable antiguo lee cada noche.
- **Ejemplo de diseño:** un almacén con un WMS de los 90 sin API y un SaaS de pedidos con API REST se integran con un agente que lee los cambios de stock (*polling*), los publica en una cola persistente con confirmación (ACK) y el SaaS los consume; si uno cae, los mensajes esperan en la cola.

### Bloque 3 · Ciberseguridad y RRHH (CE g, h, k)

**Seguridad por diseño:** auditar cada área con qué datos maneja, qué amenazas tiene y qué control aplica.

| Área | Vulnerabilidad | Control |
|---|---|---|
| API y endpoints REST | Sin autenticación robusta ni validación de entradas (inyección SQL, scraping) | OAuth 2.0 + JWT, *rate limiting*, WAF |
| Pipeline CI/CD | Secretos en el repositorio, dependencias vulnerables | SonarQube, Dependabot, HashiCorp Vault |
| Almacenamiento cloud | Buckets públicos por error | Políticas IAM estrictas, cifrado en reposo AES-256 |
| Legacy y ficheros planos | Datos sin cifrar ni trazabilidad | Cifrado, logs de auditoría, control de acceso por roles (RBAC) |
| Portal de soporte o bot de IA | Datos personales en logs de conversación | Anonimizar logs, minimizar datos, consentimiento explícito |

Las brechas que afectan a datos personales se documentan y se notifican a la AEPD (RGPD y LOPDGDD; plazo en "Errores corregidos").

**Idoneidad de los RRHH (criterio k):**
- **Upskilling:** profundizar en las competencias del puesto (un desarrollador que aprende seguridad).
- **Reskilling:** reconversión a otro perfil (un técnico de soporte que pasa a infraestructura cloud).
- **Gestión del cambio:** comunicación, liderazgo visible, formación gradual y margen para equivocarse.
- **Matriz de idoneidad:** rol actual → brecha → plan de formación → rol objetivo (por ejemplo, SysAdmin local → AWS + Terraform → Cloud Engineer; desarrollador junior → OWASP Top 10 + SonarQube → DevSecOps). Se revisa al menos cada 6 meses.
- **Riesgos de no hacerlo:** inversión infrautilizada, configuraciones erróneas que abren brechas, proyectos bloqueados, rotación de personal y dependencia de un único experto externo.

### Bloque 4 · Documentación y hoja de ruta (CE j)

| Fase | Contenido | Entregable |
|---|---|---|
| 1 · Meses 1-3 · Diagnóstico y capacitación | Auditoría de procesos, mapa de áreas digitalizables, brechas de talento, formación prioritaria | Informe de diagnóstico + matriz de RRHH |
| 2 · Meses 4-7 · Integración y ciberseguridad | Middleware, APIs, migración a la nube, auditoría de seguridad por área | Arquitectura desplegada + informe de auditoría |
| 3 · Meses 8-12 · Gobierno de datos y optimización | Pipeline ETL, cuadro de mando de los OKRs, reporting automático | Dashboard operativo + memoria ejecutiva |

Cada fase lleva responsable, presupuesto, criterios de aceptación y plan de comunicación. La hoja de ruta se representa con un **diagrama de Gantt** (tareas, dependencias, hitos, responsables) y se revisa en cada fase.

### Errores corregidos
- Ninguno propio todavía: aquí van los fallos al explicar estos conceptos, cada uno con su tarjeta.
- **Error del material:** el manual dice que una brecha de datos personales se notifica a la AEPD en un máximo de **7 horas**. El RGPD (art. 33) fija **72 horas** desde que se tiene constancia. Es probable que en el examen o en la rúbrica cuente el dato correcto, pero conviene confirmarlo.

## Idea clave

Un plan de transformación digital empieza por los objetivos medibles del negocio y termina en una hoja de ruta por fases; en medio, integra lo nuevo con lo antiguo, protege cada área y prepara a las personas que lo van a usar.

## Fuente y fecha

Manual pedagógico del RA6 "Digitalización aplicada a los sectores productivos", subido el 23-10-2026 (PDF), bloques 1 a 4.

## Aplicación a un caso

Explicar con tus palabras, sin mirar, y comparar después con la versión plegada. Cinco líneas por caso como máximo.

**1. Un OKR propio.** Para una clínica dental que da las citas por teléfono, escribe un objetivo y dos key results. Explica por qué tus KR cumplen las reglas.

> [!success]- Una versión posible
> Objetivo: que los pacientes pidan cita sin depender del teléfono. KR1: el 60 % de las citas se piden por la web en 6 meses. KR2: las llamadas a recepción bajan un 40 % en el mismo plazo. Cumplen las reglas porque son números, tienen plazo y se pueden comprobar con los datos del sistema de citas y de la centralita.

**2. Lo nuevo y lo antiguo.** Explica para qué sirve una cola de eventos cuando un sistema moderno tiene que hablar con uno antiguo que a veces se cae.

> [!success]- Una versión posible
> El sistema moderno no llama directamente al antiguo: deja cada mensaje en una cola (RabbitMQ, Kafka) y sigue trabajando. El antiguo los recoge cuando puede. Si está caído, los mensajes esperan guardados en disco y no se pierden; al volver, los procesa en orden. Así ninguno de los dos bloquea al otro.

**3. Upskilling o reskilling.** En una empresa que se pasa a la nube hay un administrador de servidores físicos y un técnico de soporte. Explica qué necesita cada uno y por qué el plan fracasa si no se hace.

> [!success]- Una versión posible
> El administrador hace upskilling: ya administra sistemas y aprende cloud e infraestructura como código. El técnico de soporte, si va a otro puesto (por ejemplo, operación cloud), hace reskilling: cambia de perfil. Sin ese plan, la nube se configura mal (brechas de seguridad), el proyecto se atasca por falta de gente que sepa y la empresa depende de un consultor externo.

## Conexión con lo técnico

- El **middleware** del bloque 2 es un endpoint Express: lo mismo que se programa en DWES (allí en PHP).
- Los **controles de seguridad** (validar entradas, JWT, secretos fuera del repositorio, permisos mínimos) son los de [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|PDO y sentencias preparadas]] y de [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|Git y `.env` en Despliegue]].
- **CI/CD, contenedores y nube** de las fases 2 y 3 son el temario de Despliegue (UT07 nube, UT08 integración continua).
- El **dashboard de OKRs** es un frontend con datos en tiempo real, como el de la integración IT/OT de la [[02-Areas/DAW/Año-2/Digitalizacion-Sect-Productivos/Unidades/UT01-Fundamentos-IT-OT|UT01]].

## Apuntes originales de clase

Texto de la sección del aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
UT6.Proyecto de Transformación
RA6: Desarrolla un proyecto de transformación digital de una empresa de un sector relacionado con el título, teniendo en cuenta los cambios que se deben producir en función de los objetivos de la empresa.
Peso sobre la nota final: 25%
Tercera Evaluación
Presentación contenido y ejemplo
Esta es la presentación del contenido general del RA con su aplicación práctica.
Ejemplo de proyecto
Este material representa el esqueleto con un ejemplo práctico del objetivo que se busca en el proyecto a entregar, sin embargo, no es un material exhaustivo y le fatal mucho contenido. Sirve para fijarse en la estructura y tener una mejor comprensión del objetivo de aprendizaje del módulo. PERO NO SERIA SUFICIENTE PARA APROBAR, le faltan muchos detalles de lo que vamos a ver en clase.
Proyecto Digitalación
Apertura: viernes, 23 de octubre de 2026, 00:00
Cierre: lunes, 11 de enero de 2027, 23:59
Rúbrica
En este documento se muestra la rúbrica que se aplicará al proyecto que debe entregarse al final del módulo, así como la correlación de los apartados con el contenido de todo el módulo.
```

## Dudas / por aclarar
- El plazo de notificación de brechas (7 horas en el manual, 72 horas en el RGPD): ¿cuál se pide? → Preguntas para el profesor

## Cómo lo aplico

En cualquier propuesta técnica: empezar por el objetivo y cómo se medirá, prever cómo convivirá con lo que ya existe, revisar la seguridad de cada pieza nueva y pensar quién la va a mantener.

## Preguntas de repaso
¿Por qué se dice que la transformación digital no es un fin tecnológico?;;Porque es un medio para objetivos de negocio: primero se decide qué se quiere conseguir y cómo medirlo, y luego la tecnología.
OKR;;;Objectives and Key Results: un objetivo cualitativo y ambicioso más resultados clave numéricos, con plazo y verificables.
¿Qué reglas debe cumplir un Key Result?;;Ser numérico, tener un plazo claro y poder verificarse de forma objetiva.
Sistema legacy;;;Sistema heredado y antiguo (a menudo sin API) con el que lo nuevo tiene que convivir.
Middleware de integración;;;Capa intermedia que traduce y enruta mensajes entre sistemas distintos sin modificarlos.
API gateway;;;Punto de entrada único a los microservicios que gestiona autenticación, límite de peticiones, logs y enrutamiento.
¿Qué problema resuelve una cola de eventos (RabbitMQ, Kafka)?;;Desacopla a quien envía de quien recibe: si el receptor va lento o se cae, los mensajes esperan en la cola sin perderse.
¿Qué significa seguridad por diseño?;;Que la seguridad forma parte del diseño desde el principio, no se añade al final; cada área nueva amplía la superficie de ataque.
Control para una API REST sin autenticación ni validación de entradas;;OAuth 2.0 + JWT, rate limiting y un WAF; además validar las entradas.
Control para secretos en un pipeline CI/CD;;Sacarlos del repositorio a un gestor de secretos (HashiCorp Vault) y revisar dependencias (Dependabot, SonarQube).
¿En qué plazo se notifica a la AEPD una brecha de datos personales según el RGPD?;;En un máximo de 72 horas desde que se tiene constancia (art. 33 RGPD). El manual dice 7 horas por error.
Diferencia entre upskilling y reskilling;;Upskilling: profundizar en las competencias del puesto actual. Reskilling: reconvertirse a un perfil distinto.
Gestión del cambio;;;Plan de comunicación y acompañamiento que reduce la resistencia: liderazgo visible, formación gradual y margen para el error.
¿Qué tiene una matriz de idoneidad de RRHH?;;Rol actual, brecha detectada, plan de capacitación y rol objetivo.
¿Qué riesgos tiene ignorar la idoneidad de los RRHH?;;Inversión infrautilizada, configuraciones con brechas, proyectos bloqueados, rotación de personal y dependencia de un experto externo.
Las tres fases de la hoja de ruta del manual;;1) Diagnóstico y capacitación. 2) Integración de infraestructuras y ciberseguridad. 3) Gobierno de datos y optimización.
¿Qué debe incluir cada fase de la hoja de ruta?;;Responsable, presupuesto estimado, criterios de aceptación y plan de comunicación interna.
¿Con qué herramienta visual se representa la hoja de ruta?;;Con un diagrama de Gantt: tareas, dependencias, hitos y responsables.

## Relacionado
- [[02-Areas/DAW/Año-2/Digitalizacion-Sect-Productivos/Unidades/UT01-Fundamentos-IT-OT|UT01 — Fundamentos IT/OT]]
- Referencia del proyecto (no se trabaja aquí): rúbrica y ejemplo Kayaks Eco-Nashira (el aula avisa de que el ejemplo es solo un esqueleto y no bastaría para aprobar)
- Adjuntos: manual de la UT6
