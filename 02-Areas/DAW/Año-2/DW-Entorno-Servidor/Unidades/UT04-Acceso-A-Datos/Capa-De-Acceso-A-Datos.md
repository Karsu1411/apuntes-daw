---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "En tres capas, todo el SQL vive en funciones de acceso a datos (pdo.php); la capa de negocio decide si una operación está permitida y las vistas solo pintan, sin SQL"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), enunciado de RA6 y soluciones «Tienda online» (pdo.php con funciones CRUD)"
aliases: ["Capa de datos en tres capas (PHP)"]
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

# Capa de acceso a datos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

La aplicación mantiene **tres capas**: **presentación** (vistas HTML que pintan), **negocio** (decide qué está permitido: stock suficiente, pedido pendiente) y **acceso a datos** (las funciones que hablan con la base de datos). Todo el SQL está en la capa de datos, que **solo persiste**: no repite las reglas de negocio. Las vistas nunca llevan SQL. Las sesiones y los arrays sirven para el estado temporal (usuario, carrito), no como sustituto de la base de datos.

## Sintaxis

```text
vista (productos.php)  →  negocio (negocio.php)          →  datos (pdo.php)
pinta y recoge          decide: ¿se puede servir?          SELECT / INSERT / UPDATE / DELETE
```

```php
// pdo.php — capa de datos: una función por operación, siempre preparada
function consulta_producto_por_codigo(PDO $bd, string $codigo): array|false {
    $stmt = $bd->prepare('SELECT codigo, nombre, precio, stock FROM producto WHERE codigo = ?');
    $stmt->execute([$codigo]);
    return $stmt->fetch();
}
```

## Ejemplo mínimo

```php
<?php
// negocio.php — usa la capa de datos y aplica la regla
require_once 'pdo.php';
function se_puede_vender(PDO $bd, string $codigo, int $cantidad): bool {
    $producto = consulta_producto_por_codigo($bd, $codigo);
    return $producto !== false && $cantidad > 0 && $cantidad <= $producto['stock'];
}
$bd = conectar();
var_dump(se_puede_vender($bd, 'PR1', 205));   // bool(false): stock 200
```

## Errores encontrados

- SQL dentro de la vista (`$bd->query(...)` en mitad del HTML).
- Reglas de negocio dentro de la consulta de la capa de datos ("solo borra si no tiene pedidos" escrito en el SQL de borrado): el enunciado de RA6 pide que la capa de datos solo persista y la de negocio decida.
- Guardar los registros de negocio solo en arrays o en `$_SESSION`: en RA6 tienen que estar en MySQL (la sesión, solo para el usuario y el estado de navegación).

## Cuándo usarlo frente a alternativas

- **Funciones en `pdo.php` frente a una clase:** las funciones (como en las soluciones del aula) bastan para el RA6; una clase por entidad ordena mejor proyectos grandes y es lo que llega con MVC y Symfony (UT06).
- **Pasar `$bd` como parámetro frente a llamar a `conectar()` dentro:** pasarla permite usar la misma conexión y la misma [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Transacciones-PDO|transacción]] en varias funciones.

## Preguntas de repaso
¿Qué hace cada una de las tres capas?;;Presentación: pinta y recoge datos. Negocio: decide si una operación está permitida. Acceso a datos: ejecuta el SQL y persiste.
¿Dónde va el SQL y dónde las reglas de negocio en RA6?;;El SQL, solo en la capa de acceso a datos; las reglas, en la de negocio, sin repetirlas en la de datos.
¿Por qué conviene pasar la conexión `$bd` como parámetro a las funciones de datos?;;Para usar una sola conexión por petición y poder meter varias funciones en la misma transacción.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Conexion-PDO|Conexión PDO]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/CRUD-Modular|CRUD modular]]
- Enunciado de la parte práctica del RA6
