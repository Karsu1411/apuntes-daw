# Cómo funciona la sincronización

Este repositorio público se rellena solo a partir de un repositorio
privado (`Karsu1411/obsidian-vault`, un vault de Obsidian). El repositorio
privado no sabe nada de este: todo vive aquí.

## Flujo

El workflow [`.github/workflows/sincronizar.yml`](../.github/workflows/sincronizar.yml)
se lanza cada 15 minutos (`schedule`) o a mano (`workflow_dispatch`, con la
opción *forzar*). Nunca se lanza desde pull requests.

1. Con la API de GitHub pide el SHA del último commit de la rama `master`
   del vault que toca `02-Areas/DAW/Año-2/`.
2. Lo compara con el de [`.ultimo-sha`](../.ultimo-sha). Si es el mismo (y
   no se ha pedido forzar), termina sin hacer nada.
3. Si ha cambiado, hace un checkout disperso del vault en ese commit: solo
   `02-Areas/DAW/Año-2/`, sin el resto del vault.
4. [`copiar_y_sanear.py`](../.github/scripts/copiar_y_sanear.py) copia de
   cada módulo solo `Unidades/`, `Temas/` y `Gramatica/`, y deja fuera:
   cualquier carpeta `Adjuntos/` (imágenes incluidas), cualquier archivo
   con «examen» o «entrega» en el nombre, y las notas con la etiqueta
   `flujo/incompleto` (unidades aún sin contenido: se publican solas cuando
   la pierden) o `formato/examen` (preparación de exámenes). Después sanea
   cada nota:
   - quita las secciones cuyo título habla de exámenes, recuperaciones o
     calificaciones (por ejemplo «Errores de examen»), los recuadros
     (*callouts*) con ese título y las líneas sueltas sobre exámenes
     propios;
   - los enlaces `file:///` y `notion.so` se quedan en solo texto;
   - los correos `@educa.madrid.org` pasan a «[correo omitido]»;
   - los `[[enlaces]]` a notas que no se publican pasan a solo texto, y las
     imágenes incrustadas, a «*[imagen no publicada]*».

   En el log solo escribe recuentos, nunca el contenido de las notas.
5. `rsync --delete` lleva el resultado a este repositorio, protegiendo
   `.git/`, `.github/`, `docs/`, `README.md` y `.ultimo-sha`. Lo que deja
   de publicarse en el vault se borra aquí.
6. [`indice.py`](../.github/scripts/indice.py) regenera el índice del
   README (entre las marcas `INDICE:INICIO` e `INDICE:FIN`).
7. [`commits.py`](../.github/scripts/commits.py) hace un commit por módulo
   que nombra las unidades cambiadas (con cuántas notas se añaden,
   modifican o borran en cada una) y, al final, otro con el índice y
   `.ultimo-sha`. Los mensajes salen solo de los archivos cambiados. Después, `git push` con el `GITHUB_TOKEN` del workflow
   (permiso `contents: write`).

[`sincronizar.sh`](../.github/scripts/sincronizar.sh) encadena los pasos 4
a 7 y se puede probar en local:

```bash
bash .github/scripts/sincronizar.sh /ruta/al/vault/02-Areas/DAW/Año-2 . <sha>
```

## Secreto

`VAULT_READ_TOKEN`: token *fine-grained* con acceso solo a
`Karsu1411/obsidian-vault` y permiso **Contents: Read-only**. Se guarda con:

```bash
gh secret set VAULT_READ_TOKEN -R Karsu1411/apuntes-daw
```

Cuando caduque, el workflow falla en el paso 1 con un error de la API: se
genera otro y se vuelve a guardar con el mismo comando.

## Avisos

- GitHub no garantiza la puntualidad del `schedule`: con carga, la
  ejecución se puede retrasar o saltar.
- En repositorios públicos, GitHub desactiva los workflows programados
  tras 60 días sin actividad en el repositorio. Si pasa, se reactivan en
  la pestaña *Actions*.
- Para cambiar qué se publica, editar `copiar_y_sanear.py` y lanzar el
  workflow a mano con *forzar*.
