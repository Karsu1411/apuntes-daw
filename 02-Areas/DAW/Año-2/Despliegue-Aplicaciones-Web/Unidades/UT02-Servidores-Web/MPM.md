---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "El MPM decide cómo atiende Apache varias peticiones a la vez: prefork (un proceso por petición), worker (procesos con hilos) o event (como worker, con las conexiones inactivas aparte); MaxRequestWorkers marca el límite"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 3 y 4"
aliases: ["MPM prefork, worker y event (Apache)"]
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

# MPM (modelo de procesamiento)

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

El **MPM** (*Multi-Processing Module*) es el módulo que decide cómo atiende Apache varias peticiones a la vez. Solo puede haber uno cargado. Cada MPM tiene sus parámetros de capacidad, y el más importante es **`MaxRequestWorkers`**: cuántas peticiones puede atender a la vez. Al llegar a él, las nuevas esperan y el error log lo avisa.

## Sintaxis

| MPM | Cómo trabaja | Cuándo |
|---|---|---|
| `prefork` | Un proceso por petición; más memoria | Código que no admite hilos (el antiguo `mod_php`) |
| `worker` | Varios procesos con varios hilos cada uno | Menos memoria que prefork |
| `event` | Como worker, pero las conexiones inactivas en keep-alive las lleva un hilo aparte | Por defecto en Ubuntu y en la imagen `httpd` |

```apache
# /etc/apache2/mods-available/mpm_event.conf
<IfModule mpm_event_module>
    StartServers             2    # procesos al arrancar
    MinSpareThreads         25    # hilos libres mínimos
    MaxSpareThreads         75    # hilos libres máximos
    ThreadLimit             64
    ThreadsPerChild         25    # hilos por proceso
    MaxRequestWorkers      150    # peticiones simultáneas máximas
    MaxConnectionsPerChild   0    # 0 = el proceso nunca se recicla
</IfModule>
```

Procesos hijos máximos = `MaxRequestWorkers` / `ThreadsPerChild` (150 / 25 = 6).

## Ejemplo mínimo

```bash
apache2ctl -V | grep -i mpm             # Server MPM: event
sudo a2dismod mpm_event                 # primero se quita el actual
sudo a2enmod mpm_prefork
sudo apache2ctl configtest && sudo systemctl restart apache2
apache2ctl -V | grep -i mpm             # Server MPM: prefork
```

Cómo verificarlo: `apache2ctl -V` dice el MPM activo; el `MaxRequestWorkers` que cuenta es el del fichero de ese MPM (`grep -rn MaxRequestWorkers /etc/apache2/` lo enseña en los tres).

## Errores encontrados

- `a2enmod mpm_prefork` sin desactivar `mpm_event`: se niega por conflicto.
- Cambiar de MPM con `reload`: hace falta `restart`.
- Subir `MaxRequestWorkers` sin mirar la RAM: si no cabe, el sistema tira de disco (swap) y todo va más lento que antes. Valor razonable = memoria para Apache / consumo por proceso (`ps`, `top`); más importante aún en un contenedor con memoria limitada.
- Mirar los parámetros del fichero de otro MPM: solo vale el del cargado (`<IfModule ...>`).

## Cuándo usarlo frente a alternativas

- **`event` frente a `prefork`:** `event` salvo que haga falta código no seguro con hilos; `prefork` gasta un proceso entero por petición.
- **Subir capacidad frente a otras medidas:** antes de subir `MaxRequestWorkers`, bajar `KeepAliveTimeout` o servir lo estático de forma más eficiente ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Carga|pruebas de carga]] para medirlo).

## Preguntas de repaso
Diferencia entre los MPM prefork, worker y event;;prefork: un proceso por petición. worker: procesos con hilos. event: como worker, pero las conexiones inactivas no ocupan un hilo de trabajo (el de Ubuntu).
¿Qué marca `MaxRequestWorkers` y qué pasa al alcanzarlo?;;Las peticiones simultáneas máximas; las nuevas esperan (lentitud) y Apache lo anota en el error log.
Con `MaxRequestWorkers 150` y `ThreadsPerChild 25`, ¿cuántos procesos hijos como máximo?;;6 (150 / 25).
¿Por qué no basta con subir mucho `MaxRequestWorkers`?;;Cada petición consume memoria; si se supera la RAM, el sistema usa swap y el servidor va más lento.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Keep-Alive|Keep-alive]]: lo que mejora `event`
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Modulos-De-Apache|Módulos de Apache]]: el MPM es un módulo más
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Carga|Pruebas de carga]]: dónde se ve el límite
