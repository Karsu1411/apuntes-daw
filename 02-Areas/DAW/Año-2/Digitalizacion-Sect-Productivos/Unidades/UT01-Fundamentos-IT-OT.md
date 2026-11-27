---
tipo: apunte
ambito: daw/año-2/digitalizacion-sect-productivos/unidades
estado: activo
fecha: 2026-10-27
resumen: "Digitalizar frente a transformar, entornos IT y OT y su integración, modelos de empresa, economía lineal frente a circular, sostenibilidad (ESG, ODS 12 y 13) y análisis de procesos productivos"
fuente: "Aula virtual de Digitalización (Sara Martín), UT1 Fundamentos IT/OT (RA1): \"Manual de aprendizaje: digitalización, sostenibilidad y arquitectura de procesos\", presentación \"Modelos de empresa, digitalización y el medio ambiente\", esquema del modelo circular y hojas de datos VentasTienda y TechWeb Solution"
autoria: ia
revisado_ia: 
tags: [formato/clase, tema/transformacion-digital, tema/sostenibilidad, flashcards/digitalizacion, flujo/revisar]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-clase, karsu-naturaleza-conceptual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# UT01 — Fundamentos IT/OT

**Parte de:** [[02-Areas/DAW/Año-2/Digitalizacion-Sect-Productivos/Unidades/_MOC|Unidades]]

> [!note] Ampliado
> "Ideas clave" y "Notas" desarrollan los apuntes de clase; no son texto
> literal. Lo que se tomó en clase, tal cual, está en "Apuntes originales
> de clase".

## Ideas clave
- **Digitalizar** es cambiar el medio (papel → formulario web y tabla SQL, mismo proceso); **transformar digitalmente** es cambiar el modelo (procesos rediseñados alrededor de datos, integración y automatización).
- **IT** gestiona el dato (ERP, CRM, bases de datos, APIs: el "cerebro"); **OT** actúa sobre el mundo físico (sensores, PLC, SCADA, robots: el "músculo"). La **convergencia IT/OT** las une, por ejemplo con un dashboard IoT.
- La **economía lineal** es extraer → fabricar → usar → desechar; la **circular** diseña para reparar, reutilizar y reciclar (las 9R). Digitalizar un modelo lineal lo hace más eficiente, pero no sostenible.
- La sostenibilidad se mide con criterios **ESG** y se alinea con los **ODS 12** (producción y consumo responsables) y **13** (acción por el clima).
- Todo proceso es **entradas → transformación → salidas**; se digitaliza primero lo repetitivo, lo que genera datos y los puntos de control.

## Notas

### RA1 y evaluación

**RA1:** analiza el concepto de digitalización y su repercusión en los sectores productivos según la actividad de la empresa, identificando entornos IT y OT característicos. Pesa un **15 %** de la nota final y es de la primera evaluación.

**Instrumentos conocidos:**
- Tarea "Definición e identificación del proceso a transformar": apartado 1.1 (empresa, AS-IS y TO-BE) con la plantilla del proyecto del RA6 (enunciado).
- Otros instrumentos (examen, actividades): sin confirmar (pregunta abierta).

### Digitalización frente a transformación digital

| | Analógico (pasado) | Digitalización (el puente) | Transformación digital (el futuro) |
|---|---|---|---|
| Qué es | Registros manuales, papel, procesos desconectados | Convertir formatos sin cambiar el proceso | Reorganización integral: automatización e integración de sistemas |
| Ejemplo | Hoja de pedido en papel | Formulario web que guarda el pedido en SQL | El pedido genera la factura, descuenta el stock y programa la entrega solo |
| Meta | — | Eficiencia de una tarea aislada | Nuevo modelo de negocio y decisiones en tiempo real |

Criterio clave: **la digitalización es un cambio de medio; la transformación digital, un cambio de modelo**.

### IT, OT y su integración

| | IT (Information Technology) | OT (Operational Technology) |
|---|---|---|
| Función | El "cerebro": gestión de datos, planificación, estrategia | El "músculo": interacción directa con el mundo físico |
| Herramientas | ERP, CRM, Big Data, IA, bases de datos, APIs, frontend y backend | Sensores, IoT industrial, PLC, SCADA, robótica, redes industriales (Modbus, PROFINET) |
| Objetivo | Prever la demanda y medir consumos globales | Controlar emisiones y optimizar recursos en planta en tiempo real |

**Pipeline IT/OT típico:**
1. Sensor (OT) lee la variable física (kWh, litros/min).
2. Gateway IoT publica la lectura por **MQTT** en un *topic* (`planta/energia/sensor-01`).
3. Backend (IT, Node.js o Python) se suscribe, valida y guarda en una base de datos de **series temporales** (InfluxDB, TimescaleDB).
4. API REST o WebSocket lleva los datos al **dashboard** web (React, Vue, Grafana).

### El modelo de empresa

- **ADN del modelo:** propuesta de valor (qué ofrece), recursos y procesos (cómo produce: aquí está el mayor impacto ambiental), relación con el entorno (proveedores, clientes, sociedad) y modelo económico (cómo gana dinero).
- Ejemplos: **Uber** conecta oferta y demanda con una plataforma y cobra comisión; **IKEA** combina logística física, autoensamblaje y venta online.

**Impacto y soluciones digitales por sector**

| Sector | Impacto | Solución digital |
|---|---|---|
| Primario (extracción) | Deforestación, pesticidas, metano | Sensores IoT de humedad, drones agrícolas, trazabilidad |
| Secundario (manufactura) | Emisiones GEI (CO₂, NOx), residuos industriales | Gemelos digitales, software MES, análisis en tiempo real |
| Terciario (servicios) | Consumo energético, residuos plásticos | Domótica, iluminación LED, procesos sin papel |
| Cuaternario (conocimiento) | Directo muy bajo; indirecto alto (provee soluciones) | Software para medir la huella de carbono, consultoría ESG |

### Procesos productivos

- **Entradas** (materias primas, información, energía, mano de obra) → **proceso** (actividades coordinadas) → **salidas** (producto o servicio).
- Tipos: **primarios** (crean el producto: ensamblaje, ventas, distribución; primeros candidatos a digitalizar), **de soporte o secundarios** (RRHH, compras, mantenimiento) y **tecnológicos** (gestionan la infraestructura: ERP, CRM, servidores, CI/CD, backups).
- **Mapa de flujo:** óvalo = inicio/fin, rectángulo = actividad, rombo = decisión (posible cuello de botella).
- **Qué digitalizar primero:** procesos repetitivos (facturación), generadores de datos (consumo energético de máquinas) y puntos de control (trazabilidad logística o de calidad).
- **Datos frente a información:** el dato es el registro suelto (una venta con fecha, producto, unidades y vendedor); la información es el dato procesado que sirve para decidir (ventas por mes o por categoría). Es lo que muestra VentasTienda: 1.124 ventas en bruto frente a dos tablas dinámicas.
- **Transacciones en la empresa:** TechWeb Solution SL tiene los registros de una empresa TIC por áreas: clientes y presupuestos, inventario y movimientos de almacén, proyectos y horas de desarrollo, facturas de proveedor y de cliente.

### Economía lineal frente a circular

| | Lineal | Circular |
|---|---|---|
| Ciclo de vida | Extraer → desechar | Ecodiseño → reintegrar |
| Recursos | Uso intensivo, agotamiento | Optimizados, renovables |
| Residuos | Altos, a vertedero | Bajos, se convierten en recursos |
| Papel de la digitalización | Eficiencia sin cambiar el modelo | Optimizar, rastrear y cerrar ciclos con IoT y Big Data |
| Ejemplos | Plásticos de un solo uso, *fast fashion* | Logística inversa, economía colaborativa (BlaBlaCar) |

- **La trampa de la "linealidad digitalizada":** optimizar con IT una cadena lineal reduce costes y ahorra energía, pero si la filosofía sigue siendo extraer → desechar, la empresa es tecnológicamente avanzada y ecológicamente insostenible.
- **Economía circular (las 9R):** reducir, reutilizar, reparar, reciclar...; ecodiseño, producción limpia, distribución sostenible, consumo responsable (servitización) y reciclaje.
- **Reciclaje** (transformar el residuo en material nuevo; reciclar 1 t de aluminio evita 9 t de CO₂ frente a extraer bauxita) frente a **reutilización** (usar el producto para su fin original: botellas de vidrio, piezas en reparaciones, Wallapop, Repair Café).
- **Servitización** (*Product-as-a-Service*): en vez de vender, se alquila y se mantiene. Su software necesita trazabilidad (QR, RFID), cobro recurrente, mantenimiento, logística inversa y reacondicionamiento. Ejemplo del aula: alquiler de equipos reacondicionados, con una columna `ciclos_de_vida` que cuenta cuántas veces se ha evitado desechar un equipo.

### Sostenibilidad: ESG y ODS

- **ESG:** criterios ambientales, sociales y de gobernanza para medir y reducir la huella, con marcos como la CSRD o la taxonomía verde de la UE.
- **ODS 12, producción y consumo responsables:** reducir la extracción de recursos vírgenes, certificaciones ISO 14001 y EMAS. En software: logística inversa, trazabilidad de materiales, APIs que registren el consumo por transacción.
- **ODS 13, acción por el clima:** menos combustibles fósiles y metano; desacoplar crecimiento y emisiones. En software: microservicios de huella de carbono y código eficiente.
- **Green web development:** consultas SQL optimizadas (sin `SELECT *`, con índices y paginación), bundles minificados y comprimidos, CDN y cabeceras de caché. Los centros de datos consumen entre el 1 % y el 2 % de la electricidad mundial.
- **Síntesis:** la digitalización IT/OT es el vehículo; la economía circular, el camino; la empresa ESG que vende un servicio continuo en vez de un producto para desechar, el destino.
- **Hoja de ruta:** mapear (diagramas de flujo), medir (sensores OT), rediseñar (9R, ecodiseño) y cerrar el ciclo (logística inversa). Retos: inversión inicial, formación del personal, integración con sistemas *legacy* y ciberseguridad.

### Errores corregidos
- Ninguno propio todavía: aquí van los fallos al explicar estos conceptos, cada uno con su tarjeta.
- **Error del material:** en el esquema del modelo circular, los atributos de EQUIPOS (`numero_serie`, `modelo`, `ciclos_de_vida`, `estado`...) aparecen en la tabla ALQUILERES y al revés. Lo correcto es lo del solucionario del manual: EQUIPOS lleva los datos del aparato y su ciclo de vida; ALQUILERES, `id_usuario`, `id_equipo`, fechas, `estado_contrato` y `coste_mensual_eur`.

## Idea clave

Digitalizar no basta: una empresa solo se transforma cuando sus procesos se rediseñan alrededor de los datos, une el mundo del dato (IT) con el físico (OT) y usa esa información para cerrar el ciclo de vida de lo que produce.

## Fuente y fecha

- Manual de aprendizaje de la UT1, 25-09-2026 (PDF), con 4 actividades y su solucionario.
- Presentación "Modelos de empresa, digitalización y el medio ambiente" del bloque "TD sostenible", 09-10-2026 (copia en Markdown, 15 diapositivas; original en el espejo).
- Esquema del modelo circular y hojas VentasTienda y TechWeb Solution, 02-10-2026.

## Aplicación a un caso

Explicar con tus palabras, sin mirar, y comparar después con la versión plegada. Cinco líneas por caso como máximo.

**1. La tienda de componentes (VentasTienda).** Una tienda de informática apunta cada venta en papel. Explica qué sería digitalizar, qué sería transformar y qué diferencia hay entre los datos y la información en este caso.

> [!success]- Una versión posible
> Digitalizar es meter cada venta en un formulario o una hoja de cálculo: el vendedor hace lo mismo, pero el registro ya es digital. Esas filas sueltas (fecha, producto, unidades, vendedor) son **datos**. Cuando se resumen en ventas por mes o por categoría, se convierten en **información**: qué mes se vende más, qué categoría factura más (en VentasTienda, las tarjetas gráficas)... Transformar sería que la venta descuente el stock, lance el pedido al proveedor cuando baja de un mínimo y alimente un panel que decida qué promocionar.

**2. La planta con sensores.** Una fábrica quiere controlar su consumo de agua y energía. Explica qué parte es OT, qué parte es IT y cómo llega el dato del sensor a la pantalla.

> [!success]- Una versión posible
> Los caudalímetros, medidores de potencia, PLC y el gateway que junta las lecturas son **OT**: tocan el mundo físico. El gateway publica cada lectura por MQTT. Un backend (**IT**) se suscribe, la valida y la guarda en una base de datos de series temporales; una API o un WebSocket la manda al dashboard del navegador. Integrar IT y OT permite ver el consumo en tiempo real y no a fin de mes.

**3. Alquiler de portátiles reacondicionados.** Explica por qué es un modelo circular, qué necesita su software que no necesita una tienda online normal y para qué sirve la columna `ciclos_de_vida`.

> [!success]- Una versión posible
> Una tienda normal vende y se olvida del producto (lineal). Aquí el portátil vuelve: se alquila, se repara, se reacondiciona y se vuelve a alquilar, y solo se recicla al final (circular). El software necesita saber dónde está cada equipo (trazabilidad), cobrar cada mes, registrar mantenimientos y gestionar devoluciones (logística inversa). `ciclos_de_vida` cuenta cuántas veces se ha alquilado un equipo: cuántas veces se ha evitado tirarlo, un dato para los informes de sostenibilidad.

**4. La trampa.** Una empresa de moda rápida instala un ERP y sensores que le ahorran un 20 % de energía. Explica por qué sigue sin ser sostenible.

> [!success]- Una versión posible
> Ha digitalizado un modelo lineal: produce lo mismo más barato, pero sigue extrayendo, fabricando ropa de poca vida y generando residuos. La tecnología mejora la eficiencia, no cambia el destino del producto. Sería sostenible si usara esos datos para diseñar prendas que duren, recuperarlas (logística inversa) y reutilizarlas o reciclarlas.

## Conexión con lo técnico

- **API REST con campos de sostenibilidad:** el payload de alta de un paquete (actividad 1) puede llevar `es_reacondicionado`, `material_empaque` o `huella_carbono_estimada_kg`, y así el reporting ESG sale de los propios datos. Es el mismo diseño de API que en DWES.
- **Integración IT/OT** = MQTT + base de datos de series temporales + WebSocket + frontend: backend y frontend como en DWES y DWEC, con un sensor al principio.
- **Modelo circular en la base de datos:** tablas Equipos, Alquileres y Mantenimiento_Reciclaje con sus claves (actividad 3), como el modelo E/R de Bases de Datos de Año 1.
- **Diagrama de flujo** de la logística inversa (actividad 4) en Mermaid, con óvalos, rectángulos y rombos: documentación técnica con la misma simbología del mapa de procesos.
- **Green coding:** SQL eficiente, bundles pequeños y caché ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|`Cache-Control` en Despliegue]]) también reducen energía.

## Apuntes originales de clase

Texto de las secciones del aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
UT1.Fundamentos IT/OT
RA1: Analiza el concepto de digitalización y su repercusión en los sectores productivos teniendo en cuenta la actividad de la empresa e identificando entornos IT (Information Technology: tecnología de la información) y OT (Operation Technology: tecnología de operaciones) característicos.
Peso sobre la nota final: 15%
Primera Evaluación
Entender la empresa
Datos vs Información
Transacciones en la empresa
Contenido teórico y aplicación práctica
Presentación y práctica
En esta presentación se muestran los conceptos que se deben aprender en este RA y su aplicación en la vida real empresarial para practicar y entender de forma aplicada.
Actividad 1: Transformación Digital y Diseño de API REST
Actividad 2: Integración IT/OT en una Plataforma Web de Monitorización
Actividades 3 y 4: Economía Circular y Diagramado de Flujos
Ej. ER en modelo Circular
```

## Dudas / por aclarar
- Las actividades 1 a 4 del manual (con solucionario incluido): ¿son evaluables, cómo y cuándo se entregan? → Preguntas para el profesor
- El bloque "TD sostenible" no sale en el menú del curso: ¿es material de la UT1 y entra en la evaluación? → Preguntas para el profesor
- ¿Cómo se evalúa el RA1 (examen, actividades, en qué fecha)? → Preguntas para el profesor

## Cómo lo aplico

Antes de programar cualquier aplicación para una empresa, preguntar qué proceso cambia (¿solo el medio o el modelo?), qué parte toca el mundo físico y qué datos permitirían cerrar el ciclo del producto. En el diseño de la base de datos, prever el ciclo de vida completo (estados, reparaciones, devoluciones) y no solo la venta.

## Preguntas de repaso
Diferencia entre digitalización y transformación digital;;Digitalizar es cambiar el medio sin cambiar el proceso (papel → formulario web); transformar es rediseñar el proceso y el modelo de negocio alrededor de los datos y la integración.
Pon un ejemplo de digitalización y otro de transformación digital del mismo proceso de pedidos;;Digitalización: un formulario web que guarda el pedido en SQL. Transformación: el pedido genera la factura, descuenta stock, avisa a logística y alimenta un panel de decisiones.
IT (Information Technology);;;Sistemas que procesan, almacenan y analizan datos: ERP, CRM, bases de datos, APIs, frontend y backend. El "cerebro".
OT (Operational Technology);;;Hardware y software que detecta o controla procesos físicos: sensores, PLC, SCADA, robótica, redes industriales. El "músculo".
Recorrido de un dato desde un sensor industrial hasta un dashboard web;;Sensor (OT) → gateway que publica por MQTT → backend que lo guarda en una base de datos de series temporales → API REST o WebSocket → dashboard en el navegador.
¿Para qué sirve el protocolo MQTT en una integración IT/OT?;;Para que los sensores y gateways publiquen lecturas en *topics* a los que se suscribe el backend.
¿Qué cuatro piezas forman el ADN de un modelo de empresa?;;Propuesta de valor, recursos y procesos, relación con el entorno y modelo económico.
¿En qué pieza del modelo de empresa está el mayor impacto ambiental?;;En los recursos y procesos: cómo se produce y se entrega.
¿Qué son las entradas, el proceso y las salidas de un proceso productivo?;;Entradas: materias primas, información, energía, mano de obra. Proceso: actividades coordinadas que transforman. Salidas: producto o servicio entregado.
Diferencia entre procesos primarios, de soporte y tecnológicos;;Primarios: crean el producto (ensamblaje, ventas). De soporte: mantienen la operación (RRHH, mantenimiento). Tecnológicos: gestionan la infraestructura (ERP, servidores).
¿Qué procesos conviene digitalizar primero?;;Los repetitivos, los que generan datos y los puntos de control.
Símbolos de un mapa de flujo;;Óvalo: inicio o fin. Rectángulo: actividad. Rombo: decisión (posible cuello de botella).
Diferencia entre dato e información;;El dato es el registro suelto; la información es el dato procesado que sirve para decidir (ventas por mes o por categoría).
Economía lineal;;;Modelo extraer → fabricar → usar → desechar: consumo intensivo de recursos y muchos residuos.
Economía circular;;;Modelo que diseña para reducir, reutilizar, reparar y reciclar (las 9R), devolviendo los materiales al ciclo.
¿Qué es la trampa de la "linealidad digitalizada"?;;Digitalizar un modelo lineal lo hace más eficiente, pero si sigue siendo extraer → desechar, no es sostenible.
Diferencia entre reciclaje y reutilización;;Reciclar transforma el residuo en material nuevo (requiere procesarlo); reutilizar usa el producto para su fin original sin apenas transformarlo.
Servitización;;;Vender el uso de un producto como servicio (alquiler con mantenimiento) en vez de venderlo; alarga su vida útil.
¿Qué necesita el software de un modelo circular que no necesita una tienda online lineal?;;Trazabilidad del producto (QR, RFID), cobro recurrente, mantenimiento, logística inversa y reacondicionamiento.
Logística inversa;;;Gestión del retorno de productos desde el cliente (devoluciones, reparación, reciclaje).
ESG;;;Criterios ambientales, sociales y de gobernanza para medir la sostenibilidad de una empresa.
ODS 12 y ODS 13;;ODS 12: producción y consumo responsables. ODS 13: acción por el clima.
Tres prácticas de green web development;;Consultas SQL eficientes (índices, paginación, sin `SELECT *`), bundles minificados y comprimidos, y CDN con caché.
Solución digital típica del sector primario y del secundario;;Primario: sensores IoT de humedad, drones agrícolas, trazabilidad. Secundario: gemelos digitales, software MES, análisis en tiempo real.

## Relacionado
- [[02-Areas/DAW/Año-2/Digitalizacion-Sect-Productivos/Unidades/UT06-Proyecto-De-Transformacion|UT06 — Proyecto de transformación]]: donde se aplica todo
- Sostenibilidad: módulo hermano (sin material todavía)
- Adjuntos: manual de la UT1, esquema del modelo circular, VentasTienda y TechWeb Solution
- Ejercicios y soluciones del aula: ejercicios de la sesión 1 y ejercicios resueltos de la sesión 2; "Detalle por sector" de TD sostenible: 1.3 Modelos de empresa y medio ambiente y 1.4 Reciclaje y reutilización
- Enunciados, rúbricas y checklist del RA1: definición e identificación del proceso a transformar, checklist de evaluación y rúbrica de la práctica
