---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Las claves primarias y foráneas impiden duplicados y huérfanos; al violarlas, PDO lanza una PDOException con SQLSTATE 23000 que la aplicación traduce a un mensaje útil"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), esquemas tienda.sql y Pedidos.sql, solución CRUD y enunciado de RA6 (fase 5)"
aliases: ["Errores de clave foránea (PHP)"]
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

# Integridad referencial y errores de clave

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

La **integridad referencial** la garantiza la base de datos con sus restricciones: la **clave primaria** no deja repetir un registro y la **clave foránea** no deja que una fila apunte a algo que no existe (una línea de pedido de un producto inexistente) ni borrar algo que otras filas usan. Cuando una operación las viola, PDO lanza una `PDOException` con **SQLSTATE `23000`**; la aplicación la captura y explica el problema sin enseñar el error crudo.

## Sintaxis

```sql
CREATE TABLE linea_pedido (
    cod_pedido   VARCHAR(10) NOT NULL,
    cod_producto VARCHAR(10) NOT NULL,
    cantidad     INT NOT NULL,
    PRIMARY KEY (cod_pedido, cod_producto),                          -- clave primaria compuesta
    FOREIGN KEY (cod_pedido)   REFERENCES pedido(codigo),
    FOREIGN KEY (cod_producto) REFERENCES producto(codigo)          -- por defecto: no deja borrar el producto si se usa
);
```

```php
try {
    $stmt->execute([...]);
} catch (PDOException $e) {
    if ($e->getCode() === '23000') {      // violación de restricción (duplicado o clave foránea)
        $error = 'Ese código ya existe o el registro está en uso.';
    } else {
        throw $e;
    }
}
```

`$e->errorInfo[1]` da el código de MySQL para afinar: `1062` duplicado, `1451` no se puede borrar porque otra fila lo usa, `1452` la fila referenciada no existe.

## Ejemplo mínimo

```php
<?php
require_once 'pdo.php';
$bd = conectar();
try {
    $bd->prepare('DELETE FROM producto WHERE codigo = ?')->execute(['PR1']);   // PE1 y PE3 lo usan
} catch (PDOException $e) {
    echo $e->getCode(), ' ', $e->errorInfo[1], "\n";   // 23000 1451
    echo "No se puede borrar: hay pedidos con ese producto\n";
}
```

## Errores encontrados

- Dar por hecho que un `INSERT` con un código repetido "no hace nada": falla con `23000` / `1062` (en la solución CRUD del aula acaba en "Error interno").
- Mostrar `$e->getMessage()` al usuario: enseña nombres de tablas y restricciones.
- Comparar `getCode()` con un entero: es una cadena (`'23000'`).
- Tablas MyISAM o creadas sin `FOREIGN KEY`: no hay integridad que proteja (el `Pedidos.sql` del aula añade las claves foráneas al final con `ALTER TABLE`).

## Cuándo usarlo frente a alternativas

- **Comprobar antes frente a capturar el error:** comprobar antes (un `SELECT`) da mensajes mejores y es lo que pide el enunciado ("comprobar que el registro existe"); capturar el `23000` cubre lo que se escape. Se hacen las dos.
- **Borrado real frente a baja lógica:** si otros registros dependen de él, una baja lógica (`activo = 0`) evita el conflicto y conserva el historial; el enunciado la admite justificada.

## Preguntas de repaso
¿Qué SQLSTATE da PDO al violar una clave primaria o foránea?;;`23000` (violación de restricción de integridad).
¿Qué significan los códigos de MySQL 1062, 1451 y 1452?;;1062: valor duplicado; 1451: no se puede borrar o cambiar porque otra fila lo usa; 1452: la fila referenciada no existe.
¿Qué alternativa al borrado real evita conflictos de clave foránea?;;La baja lógica: marcar el registro como inactivo en lugar de borrarlo.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Modos-De-Error-PDO|Modos de error de PDO]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/CRUD-Modular|CRUD modular]]: borrar y dar de alta
