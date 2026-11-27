---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Un listado central con enlaces de modificar y borrar; alta, modificación y borrado llegan por POST con el id en un campo oculto, el formulario de edición se carga con los datos actuales y el borrado se confirma en dos pasos"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), presentación «Arquitectura CRUD» y solución «Tienda online CRUD»"
aliases: ["CRUD con PDO (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/base-de-datos, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# CRUD modular

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

**CRUD** son las cuatro operaciones sobre una entidad: crear (`INSERT`), leer (`SELECT`), modificar (`UPDATE`) y borrar (`DELETE`). En el patrón del aula hay una página central que **lista** los registros con enlaces "Modificar" y "Borrar"; esos enlaces solo **muestran** un formulario (GET); el cambio real llega siempre por **POST**, con el id en un campo oculto, y termina con una [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|redirección]].

## Sintaxis

| Operación | Página | Llega por | SQL | Id oculto | Termina en |
|---|---|---|---|---|---|
| Leer | `productos.php` | GET | `SELECT` | — | Tabla + mensajes |
| Crear | `add_producto.php` → `productos.php` | POST (`accion=alta`) | `INSERT` | — | Redirección al listado |
| Modificar | `update_producto.php?codigo=PR1` → `productos.php` | GET (formulario cargado) → POST | `SELECT` + `UPDATE ... WHERE codigo = ?` | Sí | Redirección |
| Borrar | `delete_producto.php?codigo=PR1` → `productos.php` | GET ("¿seguro?") → POST | `DELETE ... WHERE codigo = ?` | Sí | Redirección |

La solución del aula concentra los POST en `productos.php` con un campo oculto `accion` y un `switch`.

## Ejemplo mínimo

Formulario de modificación cargado (vista):

```php
<?php
require_once 'pdo.php';
$bd = conectar();
$stmt = $bd->prepare('SELECT nombre, precio, stock FROM producto WHERE codigo = ?');
$stmt->execute([$_GET['codigo'] ?? '']);
$p = $stmt->fetch();
if (!$p) { http_response_code(404); exit('No existe ese producto'); }
?>
<form method="post" action="productos.php">
  <input type="hidden" name="accion" value="modificacion">
  <input type="hidden" name="codigo" value="<?= htmlspecialchars($_GET['codigo']) ?>">
  <input name="nombre" value="<?= htmlspecialchars($p['nombre']) ?>">
  <input name="precio" value="<?= htmlspecialchars($p['precio']) ?>">
  <input name="stock"  value="<?= htmlspecialchars($p['stock']) ?>">
  <button>Guardar</button>
</form>
```

## Errores encontrados

- Borrar o modificar con un enlace GET: un rastreador o una recarga lo ejecutan. GET solo muestra; POST cambia.
- No comprobar que el registro existe antes de mostrar el formulario o de borrar (la solución del aula no lo hace): formulario vacío o "borrado" de algo que no estaba.
- Atributos `value` sin comillas ni escapar ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Escapar-La-Salida|escapar la salida]]).
- Fiarse del id oculto: el usuario puede cambiarlo; se valida y se comprueba de nuevo en el servidor.
- Dejar los datos de la URL sin escapar en la página de confirmación (`Codigo=<?php echo $_GET['codigo'] ?>`).

## Cuándo usarlo frente a alternativas

- **Un controlador con `accion` frente a un archivo por operación** (`add.php`, `edit.php`, `delete.php` de las diapositivas): los dos valen; el archivo por operación es más fácil de leer, el controlador único centraliza las redirecciones.
- **Borrado real frente a baja lógica:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Integridad-Referencial|integridad referencial]].

## Preguntas de repaso
¿Por qué nunca se borra un registro con un enlace GET?;;Porque GET no debe cambiar el estado: un rastreador o una recarga podrían borrar registros. Se borra con un formulario POST y el id en un campo oculto.
¿Qué hace el GET y qué hace el POST en la modificación de un CRUD?;;El GET muestra el formulario cargado con los datos actuales (SELECT); el POST, con el id oculto, hace el UPDATE y redirige.
¿Qué hay que comprobar antes de mostrar el formulario de edición o de borrar?;;Que el registro existe (SELECT por id); si no, 404 o mensaje.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG]] y [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Mensajes-Flash|Mensajes flash]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Capa-De-Acceso-A-Datos|Capa de acceso a datos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Validacion-En-Servidor|Validación en servidor]]
